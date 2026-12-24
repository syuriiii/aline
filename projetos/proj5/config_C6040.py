MAIN = f'{S}/proj5/decup/C6040.mp4'
BR = f'{S}/broll5'
OUT = f'{S}/out9'
CHUNKS = f'{S}/proj5/chunks_C6040.txt'
WORDS = f'{S}/proj5/decup/C6040_words.json'
NAME = 'aline_C6040'
SPLIT_FACE_Y = 300
MUSIC = '/tmp/claude-0/-home-user/15119ee2-9b0a-5e48-aebe-f7a10115162d/scratchpad/music/dl/twilight-market.mp3'
MUSIC_START = 40.0
REPLACE = {'O homocisteína': 'A homocisteína', 'eritreocitário': 'eritrocitário', 'eritriocitário': 'eritrocitário',
           '5 -metilfolato': '5-metilfolato', 'não engria a vida': 'não engravida', 'imune ele vai': 'imune vai'}
CUTS = [7.841, 9.76, 11.511, 15.349, 17.809, 23.565, 34.451, 37.788, 42.709, 49.132, 50.676, 53.011, 54.137, 57.808, 63.605, 65.148, 70.696, 74.157, 77.703, 80.747, 83.375, 85.46, 89.631, 91.3, 96.013]
BROLLS = [
    (3.30, 8.40, 'fiv_lab.mp4', 'split', 1.0, 0.8),          # FIV, fertilização in vitro
    (14.00, 18.30, 'exames.mp4', 'split', 5.0, 0.55),        # alguns exames
    (24.40, 29.50, 'coleta_sangue.mp4', 'split', 3.0, 0.5),  # homocisteína
    (34.391, 38.30, 'fiv_lab.mp4', 'split', 9.0, 0.8),       # formação de novas células
    (42.649, 47.60, 'salada.mp4', 'split', 2.0, 0.5),        # ácido fólico
    (49.072, 53.50, 'dna.mp4', 'full', 1.0, 0.31),           # condição genética
    (65.088, 71.30, 'tireoide.mp4', 'split', 2.0, 0.45),     # Hashimoto / ecografia de tireoide
    (77.643, 81.25, 'gestante.mp4', 'split', 1.0, 0.6),      # sequência na gestação
    (89.571, 92.00, 'nutri_plano.mp4', 'split', 2.0, 0.5),   # investigue a tua saúde
]
