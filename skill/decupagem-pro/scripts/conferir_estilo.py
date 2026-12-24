#!/usr/bin/env python3
"""Confere o vídeo final do estilo_reels.py (rode SEMPRE antes de entregar):
  1) tela dividida: metade de baixo = vídeo principal quadro a quadro, sem congelar (travadinha)
  2) B-rolls sem quadro repetido
  3) nenhuma fala sem legenda (voz > -30 dB fora de evento do .srt)
uso: python3 -I conferir_estilo.py config.py   (usa OUT/NAME/MAIN/BROLLS/SPLIT_FACE_Y do config)"""
import subprocess, sys, re, runpy, numpy as np
import os
cfg = runpy.run_path(sys.argv[1], init_globals={'S': os.path.dirname(os.path.dirname(os.path.abspath(sys.argv[1])))})
MAIN, Y, BR = cfg['MAIN'], cfg['SPLIT_FACE_Y'], cfg['BROLLS']
_r = f"{cfg['OUT']}/{cfg['NAME']}_render.json"
if os.path.exists(_r):  # valores reais usados no render (altura automática + ajuste natural)
    import json; _j = json.load(open(_r)); Y, BR = _j['SPLIT_FACE_Y'], [tuple(x) for x in _j['BROLLS']]
VID = f"{cfg['OUT']}/{cfg['NAME']}.mp4"; SRT = f"{cfg['OUT']}/{cfg['NAME']}.srt"
FPS = 24000 / 1001
def fr(f, crop):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', crop + ',scale=54:48,format=gray', '-f', 'rawvideo', '-'],
                       capture_output=True).stdout
    return np.frombuffer(a, np.uint8).reshape(-1, 48, 54).astype(float)
erros = 0
low, ref, top = fr(VID, 'crop=1080:960:0:960'), fr(MAIN, f'crop=1080:960:0:{Y}'), fr(VID, 'crop=1080:960:0:0')
n = min(len(low), len(ref))
for a, b, f, m, *_ in BR:
    i0, i1 = int(np.ceil(a * FPS)) + 1, min(int(b * FPS), n)
    rep = [round(i / FPS, 2) for i in range(i0, i1) if np.abs(top[i] - top[i - 1]).mean() < 0.03]
    msg = f'{f:22s} {m:5s} repetidos={rep}'
    if m == 'split':
        i0, i1 = i0 + int(0.25 * FPS) + 1, i1 - int(0.25 * FPS) - 1   # pula o 'empurrão' de entrada/saída
        desal = sum(1 for i in range(i0, i1) if np.abs(low[i] - ref[i]).mean() > 3)
        frz = [round(i / FPS, 2) for i in range(i0, i1)
               if np.abs(low[i] - low[i - 1]).mean() < 0.05 <= np.abs(ref[i] - ref[i - 1]).mean()]
        msg += f' desalinhados={desal} congelados={frz}'
        erros += len(frz) + (desal > 2)
    erros += len(rep) > 1
    print(msg)
a = subprocess.run(['ffmpeg', '-v', 'error', '-i', MAIN, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
x = np.frombuffer(a, np.float32); k = len(x) // 320
en = 20 * np.log10(np.sqrt((x[:k * 320].reshape(k, 320) ** 2).mean(1) + 1e-12))
tt = lambda h: int(h[:2]) * 3600 + int(h[3:5]) * 60 + int(h[6:8]) + int(h[9:]) / 1000
ev = [(tt(p), tt(q)) for p, q in re.findall(r'(\d\d:\d\d:\d\d,\d+) --> (\d\d:\d\d:\d\d,\d+)', open(SRT).read())]
cov = np.zeros(k, bool)
for p, q in ev: cov[int(p / .02):int(q / .02) + 1] = True
sem = [i * .02 for i in range(k) if en[i] > -30 and not cov[i] and ev[0][0] <= i * .02 <= ev[-1][1]]
g = []
for t in sem:
    if g and t - g[-1][1] <= .06: g[-1][1] = t
    else: g.append([t, t])
g = [(round(p, 2), round(q, 2)) for p, q in g if q - p >= .08]
print('fala sem legenda:', g); erros += len(g)
print('OK' if not erros else f'PROBLEMAS: {erros}')
