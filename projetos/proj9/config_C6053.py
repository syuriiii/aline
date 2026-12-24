S = '/tmp/claude-0/-home-user/15119ee2-9b0a-5e48-aebe-f7a10115162d/scratchpad'
MAIN = f'{S}/proj9/decup/C6053.mp4'
BR = f'{S}/broll5'
OUT = f'{S}/out10'
CHUNKS = f'{S}/proj9/chunks_C6053.txt'
WORDS = f'{S}/proj9/decup/C6053_words.json'
NAME = 'aline_C6053'
SPLIT_FACE_Y = 300
MUSIC = f'{S}/music/dl/twilight-market.mp3'
MUSIC_START = 30.0
REPLACE = {'por DTS': 'Por Trás'}
CUTS = [5.297, 9.968, 13.639, 34.451, 55.013]
BROLLS = [
    (1.80, 4.80, 'pena_carta.mp4', 'split', 1.0, 0.5),       # o Papa precisou escrever
    (5.92, 9.45, 'palacio_dama.mp4', 'full', 4.0, 0.5),      # Catarina de Aragão
    (10.59, 13.10, 'orando.mp4', 'split', 1.0, 0.5),         # jejuns e penitências
    (14.26, 17.50, 'castelo.mp4', 'split', 0.5, 0.82),     # Papa Júlio II
    (18.50, 21.10, 'mae_bebe.mp4', 'split', 3.0, 0.5),       # chance de ter filhos
    (23.00, 26.90, 'chorando_espelho.mp4', 'split', 3.0, 0.55), # várias perdas
    (30.80, 33.90, 'ampulheta.mp4', 'split', 1.0, 0.5),      # menos do que precisa por muito tempo
    (36.00, 39.90, 'queijo_pao.mp4', 'full', 2.0, 0.5),      # cortando alimento atrás do outro
    (43.50, 46.50, 'salada.mp4', 'split', 2.0, 0.5),         # não é viver de proibição
    (47.00, 50.50, 'coroa.mp4', 'split', 4.0, 0.5),          # história esquecida
    (50.44, 54.50, 'trono.mp4', 'full', 1.0, 0.5),           # outras mulheres
]
