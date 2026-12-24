MAIN = f'{S}/proj6/decup/C6044.mp4'
BR = f'{S}/broll5'
OUT = f'{S}/out9'
CHUNKS = f'{S}/proj6/chunks_C6044.txt'
WORDS = f'{S}/proj6/decup/C6044_words.json'
NAME = 'aline_C6044'
SPLIT_FACE_Y = 300
MUSIC = '/tmp/claude-0/-home-user/15119ee2-9b0a-5e48-aebe-f7a10115162d/scratchpad/music/dl/twilight-market.mp3'
MUSIC_START = 85.0
REPLACE = {'40 +,': '40+,', '40 a mais': '40+', 'Como assim, Aline': 'Como assim, Aline'}
CUTS = [6.215, 7.09, 10.844, 13.388, 19.937, 24.107, 30.489, 31.74, 35.327, 36.828, 49.132, 53.345, 63.313, 65.482, 72.364, 83.208]
BROLLS = [
    (0.80, 5.60, 'fantastico.mp4', 'split', 2.0, 0.5),       # o Fantástico trouxe à tona
    (7.70, 12.60, 'fiv_lab.mp4', 'split', 1.0, 0.8),
    (19.877, 23.50, 'coleta_sangue.mp4', 'split', 5.0, 0.5),
    (25.00, 29.80, 'fantastico.mp4', 'split', 22.0, 0.5),    # mulher 40+ mais saudável
    (31.68, 34.80, 'salada.mp4', 'split', 4.0, 0.5),
    (36.768, 40.80, 'yoga.mp4', 'full', 0.0, 0.5),
    (41.30, 44.06, 'fantastico.mp4', 'split', 43.5, 0.5),    # a idade não é o marco
    (44.00, 48.50, 'exames.mp4', 'split', 3.0, 0.55),
    (49.80, 52.70, 'mae_bebe.mp4', 'full', 16.0, 0.33),
    (56.00, 62.50, 'neg_teste.mp4', 'split', 3.0, 0.5),
    (66.20, 71.00, 'fantastico.mp4', 'split', 60.0, 0.5),    # essa série: tudo é possível
    (75.00, 80.46, 'clipboard_sangue.mp4', 'split', 1.0, 0.5),
    (80.40, 82.60, 'positivo.mp4', 'full', 4.5, 0.42),
]
