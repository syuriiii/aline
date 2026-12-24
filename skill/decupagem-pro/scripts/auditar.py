"""Auditoria do vídeo decupado: voz sem legenda (equipe/fala solta), gaguejo e repetição (retake).
uso: python3 auditar.py decup.mp4 decup_words.json"""
import json, subprocess, sys, re
import numpy as np
vid, wj = sys.argv[1], sys.argv[2]
pal = json.load(open(wj))['palavras']
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', vid, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                                 capture_output=True).stdout, np.float32)
win = 320  # 20 ms
db = 20 * np.log10(np.sqrt(np.add.reduceat(a[:len(a)//win*win]**2, np.arange(0, len(a)//win*win, win)) / win) + 1e-9)
cob = np.zeros(len(db), bool)
for w in pal:
    cob[max(0, int((w['ini'] - 0.15) / 0.02)):int((w['fim'] + 0.15) / 0.02) + 1] = True
voz = db > float(sys.argv[3]) if len(sys.argv) > 3 else db > -38
prob = []
i = 0
while i < len(db):
    if voz[i] and not cob[i]:
        j = i
        while j < len(db) and voz[j] and not cob[j]:
            j += 1
        if (j - i) * 0.02 >= 0.25:
            prob.append(f'VOZ SEM LEGENDA {i*0.02:.2f}-{j*0.02:.2f}s (pico {db[i:j].max():.0f} dB) — equipe/fala solta?')
        i = j
    else:
        i += 1
norm = [re.sub(r'[^\wà-ú]', '', w['w'].lower()) for w in pal]
for k in range(1, len(norm)):
    if norm[k] and norm[k] == norm[k-1] and norm[k] not in ('que', 'muito', 'não'):
        prob.append(f'GAGUEJO/REPETIÇÃO "{norm[k]}" em {pal[k]["ini"]:.2f}s')
for n in (3, 4):
    seen = {}
    for k in range(len(norm) - n + 1):
        g = ' '.join(norm[k:k+n])
        if g in seen and k - seen[g] < 25:
            prob.append(f'POSSÍVEL RETAKE "{g}" em {pal[seen[g]]["ini"]:.2f}s e {pal[k]["ini"]:.2f}s')
        seen[g] = k
for w in pal:
    if w.get('prob', 1) < 0.35:
        prob.append(f'PALAVRA INCERTA "{w["w"].strip()}" {w["ini"]:.2f}s (prob {w["prob"]:.2f}) — conferir tropeço')
print('\n'.join(prob) if prob else 'AUDITORIA OK')
