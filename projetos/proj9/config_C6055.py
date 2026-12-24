S = '/tmp/claude-0/-home-user/15119ee2-9b0a-5e48-aebe-f7a10115162d/scratchpad'
MAIN = f'{S}/proj9/decup/C6055.mp4'
BR = f'{S}/broll5'
OUT = f'{S}/out10'
CHUNKS = f'{S}/proj9/chunks_C6055.txt'
WORDS = f'{S}/proj9/decup/C6055_words.json'
NAME = 'aline_C6055'
SPLIT_FACE_Y = 300
MUSIC = f'{S}/music/dl/twilight-market.mp3'
MUSIC_START = 50.0
REPLACE = {'em pelástio': 'emplastro', 'preato': 'prato', 'Lini': 'Aline', 'nutricionista que sonha': 'nutricionista de quem sonha', 'não há nada': 'Não há nada', 'hoje a receita': 'Hoje a receita', 'eu sou a': 'Eu sou a', 'essa foi': 'Essa foi'}
CUTS = [4.213, 6.882, 16.058, 22.564, 24.358, 27.319, 30.822, 32.157, 42.834, 43.335, 44.044, 48.548, 49.383, 56.89, 59.184, 62.437]
BROLLS = [
    (1.00, 3.75, 'pena_carta.mp4', 'split', 1.0, 0.5),       # contam que ela chegou a beber...
    (4.83, 6.40, 'palacio_dama.mp4', 'full', 2.0, 0.5),      # Catarina de Médici
    (7.50, 10.50, 'castelo.mp4', 'split', 0.5, 0.82),        # príncipe da França
    (10.44, 13.00, 'trono.mp4', 'full', 1.0, 0.5),           # corte inteira
    (12.94, 15.50, 'neg_teste.mp4', 'split', 2.0, 0.5),      # 10 anos sem engravidar
    (16.68, 22.00, 'ervas.mp4', 'full', 0.0, 0.5),           # emplastro, chifre moído
    (24.98, 26.85, 'mae_bebe.mp4', 'split', 3.0, 0.5),       # primeiro filho nasceu
    (30.76, 32.84, 'cafe.mp4', 'full', 1.0, 0.5),            # chá da vizinha
    (32.78, 35.00, 'capsulas.mp4', 'split', 5.0, 0.6),       # cápsula da amiga
    (34.94, 38.60, 'celular.mp4', 'full', 3.0, 0.52),        # alimento milagroso da internet
    (44.66, 48.00, 'clipboard_sangue.mp4', 'split', 1.0, 0.5), # histórico, exames
    (47.94, 50.40, 'salada.mp4', 'full', 4.0, 0.5),          # o seu prato
]
