S = '/tmp/claude-0/-home-user/15119ee2-9b0a-5e48-aebe-f7a10115162d/scratchpad'
MAIN = f'{S}/proj9/decup/C6052.mp4'
BR = f'{S}/broll5'
OUT = f'{S}/out10'
CHUNKS = f'{S}/proj9/chunks_C6052.txt'
WORDS = f'{S}/proj9/decup/C6052_words.json'
NAME = 'aline_C6052'
SPLIT_FACE_Y = 300
MUSIC = f'{S}/music/dl/twilight-market.mp3'
MUSIC_START = 5.0
REPLACE = {'permitia': 'prometia', 'essa foi': 'Essa foi', 'siga o': 'Siga o'}
CUTS = [5.13, 6.548, 9.593, 15.95, 21.923, 27.095, 35.186, 39.524, 44.654, 47.741, 56.916]
BROLLS = [
    (1.20, 4.60, 'trono.mp4', 'split', 0.5, 0.5),            # imperatriz
    (7.17, 9.10, 'palacio_dama.mp4', 'full', 1.0, 0.5),      # Josefina, esposa de Napoleão
    (11.28, 13.40, 'neg_teste.mp4', 'split', 1.0, 0.5),      # não engravidava
    (13.46, 15.45, 'castelo.mp4', 'split', 1.0, 0.82),         # a partir de 1798
    (16.57, 21.40, 'termal.mp4', 'full', 0.5, 0.5),          # águas de Plombières
    (24.90, 26.60, 'coroa.mp4', 'split', 2.0, 0.5),          # queria um herdeiro
    (27.72, 30.70, 'capsulas.mp4', 'split', 5.0, 0.6),       # solução em solução
    (30.64, 34.70, 'ampulheta.mp4', 'full', 1.0, 0.5),       # dinheiro e esperança
    (40.15, 44.10, 'consulta_nutri.mp4', 'split', 1.0, 0.5), # entender o seu caso
    (45.28, 47.25, 'nutri_plano.mp4', 'full', 1.0, 0.5),     # alimentação contribui
    (48.36, 54.60, 'pena_carta.mp4', 'full', 2.0, 0.5),      # história esquecida, outras mulheres
]
