S = '/tmp/claude-0/-home-user/15119ee2-9b0a-5e48-aebe-f7a10115162d/scratchpad'
MAIN = f'{S}/proj9/decup/C6049.mp4'
BR = f'{S}/broll5'
OUT = f'{S}/out10'
CHUNKS = f'{S}/proj9/chunks_C6049.txt'
WORDS = f'{S}/proj9/decup/C6049_words.json'
NAME = 'aline_C6049'
SPLIT_FACE_Y = 300
MUSIC = f'{S}/music/dl/twilight-market.mp3'
MUSIC_START = 20.0
REPLACE = {'Lini': 'Aline'}
CUTS = [1.376, 3.837, 7.341, 10.052, 12.221, 14.306, 15.849, 22.314, 26.276, 29.863, 33.283, 37.746, 38.33, 44.294]
BROLLS = [
    (1.316, 3.30, 'casal_maos.mp4', 'split', 1.0, 0.5),      # nomes antes de dormir
    (7.281, 9.55, 'geladeira.mp4', 'full', 1.0, 0.5),        # lista na geladeira
    (14.246, 16.54, 'vinho.mp4', 'split', 1.0, 0.5),         # parou de beber
    (16.48, 18.10, 'capsulas.mp4', 'split', 5.0, 0.6),       # suplemento
    (18.04, 19.70, 'exames.mp4', 'full', 1.0, 0.5),          # exame atrás de exame
    (21.10, 24.00, 'cerveja.mp4', 'full', 2.0, 0.5),         # cerveja toda noite
    (23.94, 25.80, 'ressaca.mp4', 'split', 6.0, 0.5),        # pouco sono
    (26.90, 29.30, 'chorando2.mp4', 'split', 2.0, 0.5),      # ela disse chorando
    (33.90, 36.40, 'dna.mp4', 'split', 1.0, 0.5),            # fator masculino
    (38.95, 41.40, 'salada.mp4', 'full', 2.0, 0.5),          # fruta, verdura, peixe
    (44.92, 47.40, 'coleta_sangue.mp4', 'split', 1.0, 0.5),  # avaliação médica dos dois
]
