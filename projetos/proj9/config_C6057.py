S = '/tmp/claude-0/-home-user/15119ee2-9b0a-5e48-aebe-f7a10115162d/scratchpad'
MAIN = f'{S}/proj9/decup/C6057.mp4'
BR = f'{S}/broll5'
OUT = f'{S}/out10'
CHUNKS = f'{S}/proj9/chunks_C6057.txt'
WORDS = f'{S}/proj9/decup/C6057_words.json'
NAME = 'aline_C6057'
SPLIT_FACE_Y = 300
MUSIC = f'{S}/music/dl/twilight-market.mp3'
MUSIC_START = 15.0
REPLACE = {'Grã -Bretanha': 'Grã-Bretanha', 'de Quem Sonha em Ser Mãe': 'de quem sonha em ser mãe'}
CUTS = [4.88, 8.05, 12.262, 15.849, 18.81, 21.355, 25.901, 32.741, 36.912, 38.872, 41.375, 42.668, 44.253, 45.545, 46.838, 50.342, 56.181, 57.474]
BROLLS = [
    (0.40, 4.40, 'coroa.mp4', 'split', 1.0, 0.5),            # coroa e reino
    (5.50, 7.55, 'palacio_dama.mp4', 'full', 5.0, 0.5),      # Ana da Grã-Bretanha
    (8.67, 11.80, 'trono.mp4', 'split', 1.0, 0.5),           # família real inglesa
    (12.88, 15.39, 'castelo.mp4', 'split', 0.5, 0.82),       # príncipe Jorge
    (16.47, 18.35, 'sapatinho.mp4', 'full', 2.0, 0.4),       # um herdeiro
    (19.43, 20.90, 'gestante.mp4', 'split', 3.0, 0.6),       # 17 gestações
    (21.98, 25.40, 'chorando2.mp4', 'full', 4.0, 0.5),       # abortos, sem vida
    (26.52, 30.30, 'mae_bebe.mp4', 'split', 2.0, 0.5),       # pegou no colo
    (33.36, 36.40, 'orando.mp4', 'split', 1.0, 0.5),         # varíola levou as filhas
    (47.46, 49.85, 'pena_carta.mp4', 'split', 3.0, 0.5),     # coroa sem filho
    (50.96, 55.70, 'janela.mp4', 'full', 2.0, 0.55),         # perda em silêncio
    (57.414, 59.90, 'empresaria.mp4', 'split', 1.0, 0.5),    # volta ao trabalho
    (59.84, 61.90, 'chorando_espelho.mp4', 'split', 2.0, 0.55), # o que eu fiz de errado
    (63.00, 66.00, 'consulta_nutri.mp4', 'split', 1.0, 0.5), # acolhimento
    (66.30, 69.60, 'exames.mp4', 'full', 2.0, 0.5),          # investigação
    (74.50, 77.80, 'casal_maos.mp4', 'split', 2.0, 0.5),     # bem acompanhada
]
