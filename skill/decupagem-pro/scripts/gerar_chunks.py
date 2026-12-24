#!/usr/bin/env python3
"""Gera os blocos de legenda (frases curtas, máx 4 palavras / 24 caracteres, quebra em pontuação)
a partir de <video>_words.json -> chunks.txt (separados por ' | '). Revise o arquivo antes de renderizar.
uso: python3 gerar_chunks.py decup/C6038_words.json saida/chunks_C6038.txt"""
import json, re, sys
ws = [w['w'].strip() for w in json.load(open(sys.argv[1]))['palavras'] if w['w'].strip()]
out, cur = [], []
for w in ws:
    cur.append(w)
    chars = sum(len(x) + 1 for x in cur)
    if w.endswith(('.', '?', '!')) or (w.endswith(',') and len(cur) >= 2) or len(cur) >= 4 or chars >= 24:
        out.append(cur); cur = []
if cur: out.append(cur)
res = []
for b in out:  # junta bloco de 1 palavra solta com o anterior
    junto = sum(len(x) + 1 for x in (res[-1] + b)) if res else 99
    if res and len(b) == 1 and junto <= 32 and not res[-1][-1].endswith(('.', '?', '!')):
        res[-1] = res[-1] + b
    else:
        res.append(b)
txt = [re.sub(r'\.$', '', ' '.join(b)) for b in res]
open(sys.argv[2], 'w').write(' | '.join(txt) + '\n')
print(' | '.join(txt))
