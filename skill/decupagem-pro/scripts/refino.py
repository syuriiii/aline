"""Refino fixo de qualidade (regras do cliente):
1) altura da apresentadora na tela dividida medida no vídeo (cabeça ~70 px abaixo da divisória: nem invade, nem vão);
2) B-roll entra/sai no início de frase (troca natural, sem parecer atrasada);
3) tela dividida entra/sai com 'empurrão' suave (0.22 s, ease), sem salto."""
import json, subprocess, re
import numpy as np

ANIM = 0.22
GAP_CABECA = 95


def altura_split(main):
    import cv2
    casc = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', main],
                               capture_output=True, text=True).stdout)
    tops = []
    for i in range(16):
        t = dur * (i + 0.5) / 16
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', main, '-frames:v', '1', '-vf', 'scale=1080:1920',
                              '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
        if len(raw) != 1080 * 1920:
            continue
        g = np.frombuffer(raw, np.uint8).reshape(1920, 1080)
        f = casc.detectMultiScale(g, 1.1, 6, minSize=(140, 140))
        if len(f):
            x, y, w, h = max(f, key=lambda r: r[2] * r[3])
            tops.append(y - 0.42 * h)   # topo do cabelo ~0.42 altura do rosto acima da caixa
    if len(tops) < 4:
        return None
    topo = float(np.median(tops))
    return int(max(0, min(960, topo - GAP_CABECA))), topo


def inicios_frase(pal):
    res = []
    for k, w in enumerate(pal):
        if k == 0 or w['ini'] - pal[k-1]['fim'] >= 0.15 or re.search(r'[.,!?;:]$', pal[k-1]['w'].strip()):
            res.append(w['ini'])
    return res


def dur_src(path, cache={}):
    if path not in cache:
        cache[path] = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                                           capture_output=True, text=True).stdout)
    return cache[path]


def ajustar_brolls(brolls, pal, cuts, br):
    fr = inicios_frase(pal)
    ok_ini = lambda a: not any(0 < a - c < 0.62 for c in cuts)
    ok_fim = lambda b: all(abs(b - c) >= 0.45 for c in cuts)
    out = [list(x) for x in brolls]
    for k, x in enumerate(out):
        a, b, f, modo, s0, cx = x
        colado_prev = k > 0 and brolls[k-1][1] - a > -0.1 and brolls[k-1][1] - a < 0.2
        colado_next = k + 1 < len(brolls) and b - brolls[k+1][0] > -0.1 and b - brolls[k+1][0] < 0.2
        no_corte = any(abs(a - (c - 0.06)) < 0.03 for c in cuts)
        if not colado_prev and not no_corte:
            cands = sorted((abs(p - 0.08 - a), p - 0.08) for p in fr if abs(p - 0.08 - a) <= 0.7 and ok_ini(p - 0.08))
            if cands:
                a = round(cands[0][1], 3)
        elif colado_prev:
            a = round(out[k-1][1] - 0.06, 3)
        if not colado_next:
            cands = sorted((abs(p + 0.2 - b), p + 0.2) for p in fr if -0.7 <= p + 0.2 - b <= 0.35 and ok_fim(p + 0.2)
                           and p + 0.2 - a >= 1.2 and s0 + (p + 0.2 - a) + 0.2 <= dur_src(f'{br}/{f}'))
            if cands:
                b = round(cands[0][1], 3)
        if not ok_ini(a):
            a = x[0]   # ajuste quebraria a regra do corte: mantém o original
        if not ok_fim(b):
            b = x[1]
        x[0], x[1] = a, b
    return [tuple(x) for x in out]


def expr_e(a, b, ein, eout, D=ANIM):
    pin = f'(t-{a})/{D}' if ein else '1'
    pout = f'({b}-t)/{D}' if eout else '1'
    p = f'clip(min({pin},{pout}),0,1)'
    return f'between(t,{a},{b})*({p})*({p})*(3-2*({p}))'


def animacoes(brolls):
    """flags (entra_animado, sai_animado) para cada split: sem animação quando encostado em outra B-roll."""
    res = []
    for k, (a, b, f, modo, *_r) in enumerate(brolls):
        if modo != 'split':
            res.append(None); continue
        viz_antes = any(bb >= a - 0.1 and aa < a for j, (aa, bb, *_q) in enumerate(brolls) if j != k)
        viz_depois = any(aa <= b + 0.1 and bb > b for j, (aa, bb, *_q) in enumerate(brolls) if j != k)
        res.append((not viz_antes, not viz_depois))
    return res
