"""REGRA FIXA: o vídeo final começa na primeira palavra (sem respiração/silêncio). Corta o início e desloca o SRT.
uso: python3 aparar_inicio.py entrada.mp4 entrada.srt saida.mp4 saida.srt [decup_sem_musica.mp4]"""
import subprocess, sys, re
import numpy as np
vi, si, vo, so = sys.argv[1:5]
ref = sys.argv[5] if len(sys.argv) > 5 else vi   # mede no áudio SEM música (a música tapa as pausas)
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-t', '1.5', '-i', ref, '-ac', '1', '-ar', '16000', '-map', '0:a', '-f', 'f32le', '-'],
                                 capture_output=True).stdout, np.float32)
db = [20 * np.log10(np.sqrt((a[i*320:(i+1)*320]**2).mean()) + 1e-9) for i in range(len(a) // 320)]
# ataque da voz: 2 janelas seguidas acima de -30 dB (respiração fica abaixo)
L = next((i for i in range(len(db) - 1) if db[i] > -30 and db[i+1] > -30), 0)
# ataque da sílaba: volta no som contínuo no máximo 0.10 s (respiração longa colada não entra)
i = L
while i > 0 and db[i-1] > -52 and L - i < 5:
    i -= 1
# consoante fraca separada por micro-pausa (ex.: o "F" de "Faltavam"): pausa <= 0.08 s + rajada de 0.06-0.22 s
j = i
while j > 0 and db[j-1] <= -52 and i - j < 4:
    j -= 1
if 0 < i - j <= 4:
    k = j
    while k > 0 and db[k-1] > -52:
        k -= 1
    if 3 <= j - k <= 11 and (k == 0 or db[k-1] <= -52):
        i = k
on = i * 0.02
cut = max(0.0, round(on - 0.04, 2))
if cut < 0.1:
    cut = 0.0
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{cut}', '-i', vi, '-af', 'afade=t=in:st=0:d=0.05', '-c:v', 'libx264', '-crf', '17',
                '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', vo], check=True)
ms0 = int(cut * 1000)
def f(m):
    ms = max(0, int(m[1]) * 3600000 + int(m[2]) * 60000 + int(m[3]) * 1000 + int(m[4]) - ms0)
    return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
open(so, 'w').write(re.sub(r'(\d\d):(\d\d):(\d\d),(\d{3})', f, open(si).read()))
print(f'início aparado {cut:.2f}s (voz começa em {on:.2f}s)')
