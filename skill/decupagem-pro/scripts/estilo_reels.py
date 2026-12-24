#!/usr/bin/env python3
"""Estilo Reels: legendas amarelas itálico + B-rolls (split/full) + música de fundo.
uso: python3 -I estilo_reels.py config.py [--rascunho] [--so-legenda]
config.py define: MAIN, BR, OUT, NAME, CHUNKS, WORDS, CUTS, BROLLS, SPLIT_FACE_Y, REPLACE, MUSIC, MUSIC_START.
Dentro do config, S = pasta-mãe da pasta do config."""
import json, os, re, subprocess, sys

S = '/tmp/claude-0/-home-user/15119ee2-9b0a-5e48-aebe-f7a10115162d/scratchpad'
MAIN = f'{S}/proj2/brutos/video.mp4'
BR = f'{S}/broll'
OUT = f'{S}/out'
os.makedirs(OUT, exist_ok=True)
FPS = '24000/1001'
DRAFT = '--rascunho' in sys.argv

# (ini, fim, arquivo, modo, src_ini, centro_x)
BROLLS = [
    (5.90, 11.10, '10371542.mov', 'split', 2.0, 0.45),   # cansaço absurdo / pacientes
    (13.50, 17.50, '6562132.mov', 'full', 1.0, 0.66),    # TSH descompensou -> tubos de sangue
    (24.215, 29.60, '10205356.mp4', 'split', 0.3, 0.58),  # acompanhando os meus exames
    (37.77, 43.40, '9707009.mov', 'full', 1.2, 0.5),     # falta de concentração / névoa mental / tarefa simples
    (52.785, 57.70, '3496249.mov', 'split', 0.5, 0.55),   # perdeu disciplina, força de vontade
    (70.45, 72.50, '5895645.mov', 'full', 3.0, 0.5),     # alimentação
    (72.50, 74.70, '3101780.mov', 'full', 2.0, 0.45),    # hidratação
]
SPLIT_FACE_Y = 180
CHUNKS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chunks.txt')
WORDS = f'{S}/proj2/trabalho/video.json'
NAME = 'alina_final'
REPLACE = {'me lembra porque': 'me lembra por que'}

# cortes da decupagem (detectados frame a frame)
CUTS = [4.129, 9.134, 10.469, 14.598, 16.808, 21.355, 24.233, 28.987, 31.782, 33.450, 37.788,
        42.793, 45.420, 50.175, 52.803, 57.057, 63.605, 69.569, 73.991, 76.576, 81.164, 85.043]

MUSIC = None
MUSIC_START = 0.0
MUSIC_DB = 15   # dB abaixo da voz (integrado); ducking leve tira mais ~2-3 dB durante a fala

_cfg = next((a for a in sys.argv[1:] if a.endswith('.py')), None)
if _cfg:
    S = os.path.dirname(os.path.dirname(os.path.abspath(_cfg)))
    exec(open(_cfg).read())
    os.makedirs(OUT, exist_ok=True)


def validar():
    ok = True
    for a, b, f, *_ in BROLLS:
        for c in CUTS:
            if 0 < a - c < 0.6:
                print(f'ERRO {f}: começa {a - c:.2f}s depois do corte {c} (pisca a Alina)'); ok = False
            if abs(b - c) < 0.45:
                print(f'ERRO {f}: termina colado no corte {c}'); ok = False
        antes = [c for c in CUTS if c < b]
        if antes:
            print(f'{f:14s} {a:6.2f}-{b:6.2f}  fim {b - antes[-1]:.2f}s após corte {antes[-1]}')
        else:
            print(f'{f:14s} {a:6.2f}-{b:6.2f}  (antes do primeiro corte)')
    if not ok:
        raise SystemExit('ajuste os B-rolls')  # recorte da Alina (1080x960) na tela dividida


def run(cmd):
    print(' '.join(cmd[:6]), '...', flush=True)
    subprocess.run(cmd, check=True)


def cover(w, h, cx):
    # escala para cobrir w x h e recorta centrado em cx (fração horizontal)
    return (f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={w}:{h}:'max(0,min(iw-{w},iw*{cx}-{w}/2))':'(ih-{h})/2',setsar=1")


def prerender():
    segs = []
    for k, (a, b, f, modo, s0, cx) in enumerate(BROLLS):
        d = b - a
        seg = f'{OUT}/seg{k}.mp4'
        src = ['-ss', f'{s0}', '-t', f'{d + 0.4}', '-i', f'{BR}/{f}']
        enc = ['-r', FPS, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-an']
        if modo == 'full':
            fc = f"[0:v]fps={FPS},{cover(1080, 1920, cx)}[v]"
            run(['ffmpeg', '-v', 'error', '-y', *src, '-filter_complex', fc, '-map', '[v]', '-t', f'{d + 0.15}', *enc, seg])
        else:
            # só a metade de cima; a de baixo (apresentadora) sai do vídeo principal na passada final
            fc = f"[0:v]fps={FPS},{cover(1080, 960, cx)}[v]"
            run(['ffmpeg', '-v', 'error', '-y', *src, '-filter_complex', fc, '-map', '[v]', '-t', f'{d + 0.15}', *enc, seg])
        segs.append(seg)
    return segs


# ---------------- legendas ----------------
CORRECOES = {
    # índice de palavra não é estável; corrige por contexto no texto do bloco
}


def blocos(palavras):
    out, cur = [], []
    for w in palavras:
        cur.append(w)
        t = w['w'].strip()
        n = len(cur)
        chars = sum(len(x['w'].strip()) + 1 for x in cur)
        fim_frase = t.endswith(('.', '?', '!'))
        virgula = t.endswith(',')
        if fim_frase or (virgula and n >= 2) or n >= 4 or chars >= 24:
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    # evita blocos de 1 palavra soltos (junta com o anterior se couber)
    res = []
    for b in out:
        if res and len(b) == 1 and len(res[-1]) <= 3 and not res[-1][-1]['w'].strip().endswith(('.', '?', '!')):
            res[-1] = res[-1] + b
        else:
            res.append(b)
    return res


def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'


def texto_bloco(b):
    t = ' '.join(x['w'].strip() for x in b)
    t = re.sub(r'[.!]+$', '', t)
    t = t.replace('me lembra porque', 'me lembra por que')
    t = t.replace('lembra porque', 'lembra por que')
    return t


def em_split(t):
    return any(a <= t < b and m == 'split' for a, b, _, m, _, _ in BROLLS)


def blocos_manuais(palavras):
    norm = lambda x: re.sub(r'[^\wáàâãéêíóôõúç]', '', x.lower())
    chunks = [c.strip() for c in open(CHUNKS).read().split('|')]
    out, i = [], 0
    for c in chunks:
        ws = c.split()
        b = palavras[i:i + len(ws)]
        for a, w in zip(ws, b):
            if norm(a) != norm(w['w']) and not (norm(a) == 'por' and norm(w['w']) == 'porque'):
                raise SystemExit(f'desalinhado: {a!r} x {w["w"]!r} em {c!r}')
        i += len(ws)
        out.append((b, c))
    assert i == len(palavras), (i, len(palavras))
    return out


def energia_voz():
    import numpy as np
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', MAIN, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                       capture_output=True, check=True).stdout
    x = np.frombuffer(a, np.float32)
    n = len(x) // 320
    r = np.sqrt((x[:n * 320].reshape(n, 320) ** 2).mean(1) + 1e-12)
    return 20 * np.log10(r)


def legendas(palavras):
    bl = blocos_manuais(palavras)
    # correção contextual: "porque eu sempre digo" -> "por que"
    en = energia_voz()
    ev = []
    for i, (b, txt) in enumerate(bl):
        ini = b[0]['ini']
        prox = bl[i + 1][0][0]['ini'] if i + 1 < len(bl) else None
        fim = b[-1]['fim']
        # REGRA: legenda nunca some com ela falando -> estende enquanto houver voz (> -35 dB)
        k = int(fim / 0.02)
        while k < len(en) and en[k] > -35 and (prox is None or (k + 1) * 0.02 < prox):
            k += 1
        fim = max(fim + 0.15, k * 0.02 + 0.1)
        if prox is not None:
            fim = prox if prox - fim < 1.0 else min(fim, prox)
        for k_, v_ in REPLACE.items():
            txt = txt.replace(k_, v_)
        ev.append((ini, fim, txt))
    # parte eventos que cruzam a fronteira split/full (muda posição na hora certa)
    cortes = sorted({x for a, b, _, m, _, _ in BROLLS if m == 'split' for x in (a, b)})
    final = []
    for ini, fim, txt in ev:
        pts = [ini] + [c for c in cortes if ini < c < fim] + [fim]
        for p, q in zip(pts, pts[1:]):
            final.append((p, q, txt))
    return ev, final


def ass(final):
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Leg,Liberation Sans,56,&H0057DFFF,&H0057DFFF,&H00140C00,&H00000000,-1,-1,0,0,100,100,0,0,1,1.2,4,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    for p, q, txt in final:
        y = 960 if em_split((p + q) / 2) else 1435
        lines.append(f"Dialogue: 0,{ts(p)},{ts(q)},Leg,,0,0,0,,{{\\an5\\pos(540,{y})}}{txt}")
    return head + '\n'.join(lines) + '\n'


def srt(ev):
    def st(t):
        ms = int(round(t * 1000)); return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
    return '\n'.join(f'{i}\n{st(a)} --> {st(b)}\n{t}\n' for i, (a, b, t) in enumerate(ev, 1))


def main():
    global BROLLS, SPLIT_FACE_Y
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import refino
    pal = json.load(open(WORDS))['palavras']
    # REGRA FIXA: B-roll entra/sai no início de frase (troca natural)
    novo = refino.ajustar_brolls(BROLLS, pal, CUTS, BR)
    for o, n in zip(BROLLS, novo):
        if (o[0], o[1]) != (n[0], n[1]):
            print(f'ajuste natural {n[2]}: {o[0]:.2f}-{o[1]:.2f} -> {n[0]:.2f}-{n[1]:.2f}')
    BROLLS = novo
    # REGRA FIXA: altura da apresentadora na tela dividida medida no vídeo
    if not globals().get('SPLIT_FACE_FIXO'):
        r = refino.altura_split(MAIN)
        if r:
            SPLIT_FACE_Y = r[0]
            print(f'SPLIT_FACE_Y auto = {SPLIT_FACE_Y} (topo da cabeça ~{r[1]:.0f} px)')
    ev, final = legendas(pal)
    open(f'{OUT}/legendas.ass', 'w').write(ass(final))
    open(f'{OUT}/{NAME}.srt', 'w').write(srt(ev))
    for a, b, t in ev:
        print(f'{a:6.2f}-{b:6.2f} {t}')
    if '--so-legenda' in sys.argv:
        return
    validar()
    json.dump({'SPLIT_FACE_Y': SPLIT_FACE_Y, 'BROLLS': BROLLS}, open(f'{OUT}/{NAME}_render.json', 'w'))
    segs = prerender()
    inputs = ['-i', MAIN]
    for s in segs:
        inputs += ['-i', s]
    # tela dividida montada AQUI, do mesmo stream do vídeo principal (sem seek separado = sem travadinha)
    sp = [(a, b) for a, b, _, m, *_r in BROLLS if m == 'split']
    anim = refino.animacoes(BROLLS)
    fc = []
    if sp:
        # REGRA FIXA: 'empurrão' suave — a apresentadora desliza da posição original até a metade de baixo
        E = '+'.join(refino.expr_e(a, b, *anim[k]) for k, (a, b, _f, m, *_r) in enumerate(BROLLS) if m == 'split')
        en_sp = '+'.join(f'between(t,{a},{b - 0.001})' for a, b in sp)
        fc.append(f"[0:v]split[base][sp]")
        fc.append(f"[sp]crop=1080:960:0:{SPLIT_FACE_Y}[low]")
        fc.append(f"[base][low]overlay=x=0:y='{SPLIT_FACE_Y}+{960 - SPLIT_FACE_Y}*({E})':eval=frame:enable='{en_sp}'[m]")
        last = '[m]'
    else:
        last = '[0:v]'
    for k, (a, b, _f, modo, *_r) in enumerate(BROLLS):
        fc.append(f"[{k+1}:v]setpts=PTS-STARTPTS+{a}/TB[b{k}]")
        # B-roll de cima encostada na apresentadora: empurra ela pra baixo (sem vão nem rosto duplicado)
        y = f"{SPLIT_FACE_Y - 960}+{960 - SPLIT_FACE_Y}*({refino.expr_e(a, b, *anim[k])})" if modo == 'split' else '0'
        fc.append(f"{last}[b{k}]overlay=x=0:y='{y}':eval=frame:eof_action=pass:enable='between(t,{a},{b - 0.001})'[o{k}]")
        last = f'[o{k}]'
    fc.append(f"{last}ass={OUT}/legendas.ass[v]")
    amap, acodec = ['-map', '0:a'], ['-c:a', 'copy']
    if MUSIC:
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', MAIN],
                                   capture_output=True, text=True).stdout)
        inputs += ['-stream_loop', '-1', '-ss', f'{MUSIC_START}', '-i', MUSIC]
        mi = len(segs) + 1
        lufs = lambda f: float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(
            ['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
        # REGRA: música MUSIC_DB abaixo da voz (integrado), ganho fixo (sem bombear)
        ganho = lufs(MAIN) - MUSIC_DB - lufs(MUSIC)
        print(f'música ganho {ganho:.1f} dB')
        # música em loop, ganho fixo, ducking leve sob a voz, fade in/out
        fc.append(f"[{mi}:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={ganho:.2f}dB,"
                  f"aresample=48000,afade=t=in:st=0:d=0.8,afade=t=out:st={dur - 1.8:.3f}:d=1.8[mus]")
        fc.append("[0:a]aresample=48000,asplit[voz][sc]")
        fc.append("[mus][sc]sidechaincompress=threshold=0.05:ratio=2:attack=40:release=500[duck]")
        fc.append("[voz][duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
        amap, acodec = ['-map', '[a]'], ['-c:a', 'aac', '-b:a', '192k']
    out = f'{OUT}/{NAME}_rascunho.mp4' if DRAFT else f'{OUT}/{NAME}.mp4'
    q = ['-crf', '23', '-preset', 'veryfast'] if DRAFT else ['-crf', '17', '-preset', 'medium']
    run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', '[v]', *amap,
         '-c:v', 'libx264', *q, '-pix_fmt', 'yuv420p', '-r', FPS, *acodec, '-movflags', '+faststart', out])
    print('ok', out)


main()
