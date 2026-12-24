MAIN = f'{S}/proj3/brutos/video.mp4'
BR = f'{S}/broll3'
OUT = f'{S}/out3'
CHUNKS = f'{S}/proj3/chunks.txt'
WORDS = f'{S}/proj3/trabalho/video.json'
NAME = 'doenca_coracao_final'
SPLIT_FACE_Y = 150
REPLACE = {'Qual doença': 'Qual a doença',
           'que protegeu seu coração': 'que protegia o seu coração',
           'era como o outro hormônio': 'era com outro hormônio'}
CUTS = [5.130, 10.052, 12.471, 16.308, 19.228, 22.105, 27.986, 29.279, 31.823, 41.333,
        49.174, 50.259, 52.761, 54.388, 56.556, 59.059]
BROLLS = [
    (5.11, 10.65, '2928695.mov', 'split', 0.0, 0.5),    # é a doença do coração -> mãos no peito
    (12.45, 16.92, '8407076.mp4', 'full', 2.5, 0.5),    # faz mamografia
    (19.21, 22.71, '2752086.mov', 'split', 2.0, 0.47),   # estrogênio vai embora -> menopausa/fogacho
    (29.26, 32.42, '1264688.mov', 'full', 2.0, 0.27),  # meu colesterol deu normal -> coleta de sangue
    (36.52, 41.95, '6780818.mp4', 'full', 2.5, 0.5),    # o exame mostra só uma parte da história
    (47.30, 50.86, '2851056.mov', 'split', 2.0, 0.5),   # pergunta para o seu médico
    (59.04, 61.55, '10350739.mp4', 'full', 0.5, 0.5),   # órgão que não pode parar -> coração 3D
]
