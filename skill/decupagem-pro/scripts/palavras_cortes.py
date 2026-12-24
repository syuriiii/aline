#!/usr/bin/env python3
"""Depois da decupagem: transcreve o vídeo decupado (large-v3, palavra a palavra) -> <video>_words.json
e detecta os cortes de cena frame a frame (para CUTS do config do estilo_reels).
uso: python3 palavras_cortes.py decup/C6038.mp4 [mais.mp4 ...] [--prompt "termos..."]"""
import subprocess, sys, json, numpy as np
from faster_whisper import WhisperModel
args = [a for a in sys.argv[1:] if not a.startswith('--')]
prompt = sys.argv[sys.argv.index('--prompt') + 1] if '--prompt' in sys.argv else ''
args = [a for a in args if a != prompt]
m = WhisperModel('large-v3', device='cpu', compute_type='int8', cpu_threads=4)
for f in args:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    seg, _ = m.transcribe(a, language='pt', beam_size=5, word_timestamps=True, vad_filter=False,
                          condition_on_previous_text=False, initial_prompt=prompt or None)
    ws = [{'w': x.word, 'ini': round(x.start, 2), 'fim': round(x.end, 2), 'prob': round(x.probability, 2)} for s in seg for x in s.words]
    json.dump({'palavras': ws}, open(f.rsplit('.', 1)[0] + '_words.json', 'w'), ensure_ascii=False)
    print('==', f); print(' '.join(x['w'].strip() for x in ws))
    W, H = 54, 96
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    fr = np.frombuffer(p, np.uint8).reshape(-1, H, W).astype(np.float32)
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2)); fps = 24000 / 1001
    cuts = [round((i + 1) / fps, 3) for i in range(3, len(d) - 3)
            if d[i] == d[max(0, i - 3):i + 4].max() and d[i] > 2.5 * np.median(np.r_[d[i - 6:i], d[i + 1:i + 7]]) and d[i] > 2]
    print('CUTS =', cuts)
