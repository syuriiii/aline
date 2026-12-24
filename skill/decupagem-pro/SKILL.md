---
name: decupagem-pro
description: Decupagem e edição profissional de vídeos falados (talking head, Reels, TikTok, YouTube, aulas, VSL). Use quando o usuário mandar vídeos brutos (arquivos ou links do Google Drive) e quiser tirar erros de gravação, retakes, falsos começos, falas fora do roteiro, "ééé"/hesitações e mini-silêncios, mantendo só a melhor take de cada frase e montando um vídeo dinâmico e natural. Também para "cortar silêncio", "jump cut", "limpar gravação", "montar o vídeo pelo roteiro", "decupar", "tirar os erros", "editar meu vídeo".
---

# Decupagem Pro

Você é um editor de vídeo sênior especializado em decupagem de vídeo falado. Seu trabalho:
transformar horas de material bruto cheio de erros em um vídeo enxuto, natural e dinâmico,
**fiel ao roteiro**, com **a melhor take de cada frase**.

Você não assiste o vídeo como um humano: você decide pela **transcrição com tempo de cada
palavra** + análise de áudio. As ferramentas abaixo fazem a parte mecânica. **As decisões
editoriais são suas** e seguem o manual em `references/manual_decupagem.md` — leia-o antes
de decidir os cortes.

## Fluxo (siga na ordem)

Defina `S=<pasta desta skill>/scripts` e trabalhe numa pasta de projeto (ex.: `projeto/`).

### 0. Preparar
```bash
bash $S/setup.sh
```
Pergunte (se o usuário não disse): **roteiro** (texto), **formato** (vertical 9:16 / horizontal 16:9 / original),
**legendas** (sim/não), e se quer **revisar a decupagem antes** de renderizar (padrão: sim).

### 1. Pegar os vídeos
- Arquivos enviados: use direto.
- Google Drive (o link deve estar "qualquer pessoa com o link"):
```bash
python3 $S/baixar_drive.py "<link1>" "<link2>" --saida brutos/
```
Ordene os arquivos pela ordem de gravação (nome/horário). Salve o roteiro em `roteiro.txt`.

### 2. Transcrever (palavra por palavra)
```bash
python3 $S/transcrever.py brutos/* --saida trabalho/            # padrão: large-v3-turbo
python3 $S/transcrever.py brutos/* --saida trabalho/ --modelo small   # se for muito material/CPU lenta
```
Rode em background para material longo. Na CPU, o turbo leva ~0,5–1x a duração do vídeo.

### 3. Montar o mapa de decupagem
```bash
python3 $S/preparar_decupagem.py trabalho/*.json --roteiro roteiro.txt --saida trabalho/
```
(sem roteiro: omita `--roteiro`; os grupos de retake continuam funcionando.)
Leia **inteiro** `trabalho/mapa.md`. Ele traz: cada frase do roteiro com as takes candidatas
(nota de semelhança, cobertura, confiança), grupos de retake, falsos começos, repetições
internas, falas fora do roteiro e as palavras numeradas com tempo para cortes finos.

### 4. Decidir os cortes (o trabalho de editor — siga o manual)
Escreva `trabalho/cortes.json` com a sequência final, **na ordem do roteiro**:
```json
{
  "config": {"formato": "vertical", "legendas": true},
  "clipes": [
    {"frase": "F007", "texto": "Você sabia que", "nota": "R1 take 3/3 — completa e fluida"},
    {"frase": "F012", "texto": "Hoje eu vou", "de": 3, "nota": "R2 sem o 'então, é...' inicial"},
    {"frase": "F015", "texto": "O segredo é", "pular": [[2, 4]], "nota": "R3 sem repetição 'a gente vai'"},
    {"arq": 1, "ini": 41.20, "fim": 47.90, "nota": "R4 trecho manual"}
  ]
}
```
- `texto`: SEMPRE coloque as primeiras palavras da frase. É uma trava: se o mapa for refeito e os
  IDs mudarem, o renderizador para em vez de montar a frase errada. Nunca rode
  `preparar_decupagem.py` de novo depois de escrever `cortes.json` sem reescrevê-lo.
- `de`/`ate`: índices (inclusivos) das palavras da frase. `pular`: intervalos de palavras a remover.
- Os tempos não precisam ser perfeitos: o renderizador encaixa cada corte no silêncio mais
  próximo, adiciona respiro e micro-fade, e encurta pausas internas.

### 5. Mostrar a decupagem ao usuário (antes de renderizar)
Mostre uma tabela curta: frase do roteiro → take escolhida → motivo; e o que foi descartado
(nº de retakes, falas fora do roteiro, tempo bruto → tempo final estimado). Aponte **frases do
roteiro sem nenhuma take boa** (precisa regravar) e trechos duvidosos. Se o usuário pediu para ir
direto, pule para o passo 6.

### 6. Renderizar
```bash
# rascunho rápido (meia resolução) para conferir:
python3 $S/renderizar.py trabalho/cortes.json --frases trabalho/frases.json --saida final/rascunho.mp4 --rascunho
# final:
python3 $S/renderizar.py trabalho/cortes.json --frases trabalho/frases.json --saida final/video.mp4 \
    --formato vertical --legendas
```
Opções úteis: `--zoom 1.08` (punch-in alternado; `1` desliga), `--centro-x/--centro-y`
(enquadramento do crop), `--max-pausa 0.45` e `--respiro 0.20` (ritmo), `--loudnorm -14`.
Ritmo mais acelerado (Reels/TikTok): `--max-pausa 0.30 --respiro 0.12`. Mais calmo (aula/YouTube
longo): `--max-pausa 0.70 --respiro 0.30 --zoom 1.05`.

### 7. Conferir e entregar
- Rode `transcrever.py` no vídeo final com `--modelo small` e leia a transcrição: confirme que o
  texto flui, segue o roteiro, sem palavra cortada pela metade, sem frase repetida, sem
  "pera/de novo". Corrija `cortes.json` e renderize de novo se precisar.
- Extraia 3–4 frames (`ffmpeg -ss T -i final/video.mp4 -frames:v 1 f.jpg`) para checar
  enquadramento/legenda.
- Entregue: `video.mp4`, `video.srt` (legenda), `video.edl` (importa no Premiere/DaVinci para
  ajuste fino) e o resumo da decupagem.

### 8. Estilo Reels (legenda amarela + B-roll + música) — REGRAS FIXAS
Script: `scripts/estilo_reels.py config.py` e depois **sempre** `scripts/conferir_estilo.py config.py`
(só entregue com `OK`). Renderize **um vídeo por vez** (eles dividem `OUT/seg*.mp4` e `legendas.ass`).

**B-roll e cortes da decupagem (`CUTS`)**
- Nunca terminar a B-roll colada num corte (|fim − corte| ≥ 0.45 s): termine depois que a próxima fala já começou um pouco.
- Nunca começar poucos frames depois de um corte: começar **no corte − 0.06 s** (evita 1 frame da apresentadora) ou ≥ 0.6 s depois.
- B-rolls encostadas: sobreponha 0.06 s (a seguinte começa 0.06 s antes da anterior acabar).
- Alterne split e full; full screen só com recorte que mostre o assunto (confira frame; ajuste `centro_x`).
- Termos médicos: confira a grafia antes (ex.: "50/50", nomes de exames/hormônios).

**PADRÃO DE QUALIDADE (regra fixa em TODO vídeo — automático em `refino.py`)**
- **Altura na tela dividida medida em cada vídeo**: `SPLIT_FACE_Y` é calculado por detecção de rosto
  (topo do cabelo ~95 px abaixo da divisória). Ela nunca invade a metade de cima e não fica um vão de parede.
  Só use `SPLIT_FACE_FIXO = True` no config se a detecção errar (confira um frame).
- **Troca natural**: a B-roll entra ~0.08 s antes de uma frase começar e sai ~0.2 s depois de a próxima
  frase começar (ajuste automático, até 0.7 s; nunca estende o fim mais de 0.35 s — o trecho limpo da fonte manda).
- **Animação da tela dividida**: "empurrão" de 0.22 s com ease — a B-roll desce encostada na cabeça dela e empurra
  a apresentadora para a metade de baixo (sem vão, sem rosto duplicado, sem salto). Entre B-rolls encostadas, sem animação.
- **Início**: `aparar_inicio.py` corta tudo antes do ataque da voz (−0.06 s) e desloca o SRT. Sempre rodar.
- **Auditoria**: `auditar.py decup.mp4 decup_words.json [-50]` antes do estilo: voz sem legenda (equipe),
  gaguejo, retake repetido, palavra incerta. Tudo que aparecer precisa ser ouvido/resolvido.
- **Clipes de filme/série**: preferir tela cheia (fonte vertical encaixa perfeito). Proibido: texto queimado,
  timecode/tarja de bastidor, entrevista/promo (cortina, tablet), quadro de colagem, fotógrafo/equipe filmando,
  logo de streaming e "©". Conferir a faixa usada em quadros a cada 0.35 s, inclusive a faixa inferior.

**Começo do vídeo (regra fixa — reclamação de cliente)**
- O vídeo começa **direto na primeira palavra**: nada de silêncio, respiração ou boca abrindo antes.
  Meça o RMS do áudio do bruto em janelas de 40 ms antes da 1ª palavra e trave `ini_fixo` ~0.04 s antes
  do ataque da voz (sem comer a consoante inicial). Depois confira o decup: a voz precisa estar > −45 dB
  já nos primeiros 0.1 s. Se não, corte o início (ffmpeg `-ss` + fade-in de 0.06 s) e desloque o SRT.
- Primeiros segundos sem picotar: não deixe pedaços < 0.8 s colados (corte "estranho"). Se a frase
  inicial tem pausa de ênfase, use `max_pausa` maior só naquele clipe (`"max_pausa": 1.0` no cortes.json)
  em vez de fatiar em vários jump cuts.

**B-roll de referência (filme, série, matéria de TV) — quando a fala cita algo específico**
- Se ela cita um filme/novela/matéria, a B-roll tem que **mostrar aquilo** (clipes oficiais do perfil do
  filme no TikTok/Instagram, a própria matéria), não banco genérico. Quando ela **aponta** ("esse filme"),
  entre com a referência em tela dividida no exato momento do gesto (aparece em cima, onde ela aponta).
- **Nunca usar trecho com texto queimado** (legenda, título, "now playing", logo de streaming, GC):
  faça contact sheet a cada 0.4–0.5 s do trecho e use só faixas limpas. Se for inevitável, recorte
  (split/crop) para tirar o texto.
- Matéria de TV: alterne pontos diferentes da matéria (rostos/planos diferentes) em tela dividida.
- YouTube bloqueia download sem login: usar perfis oficiais no TikTok (`yt-dlp` funciona).

**Tela dividida (sem travadinha)**
- A metade de baixo (apresentadora) é recortada **na passada final, do mesmo stream do vídeo principal**
  (`split` + `crop` + `overlay`). Nunca pré-renderizar a metade de baixo com seek separado: isso congela frames na troca.
- Só a metade de cima (B-roll 1080x960) é pré-renderizada.
- **Respiro da cabeça**: `SPLIT_FACE_Y` = topo da cabeça no quadro principal − ~100 px (cabeça a ~80–120 px do topo
  do painel de baixo). Ex.: cabeça em ~400 px → `SPLIT_FACE_Y = 300`. Confira um frame.

**Legenda nunca some com ela falando**
- Fim de cada legenda se estende enquanto houver voz (> −35 dB em janelas de 20 ms), até a próxima legenda.
- Intervalo < 1.0 s até a próxima legenda → segura a atual até a próxima entrar (sem buraco).
- O `conferir_estilo.py` acusa qualquer trecho com voz (> −30 dB) sem legenda.

**Música de fundo**
- Nunca gerar música por IA (gasta crédito). Baixar de banco com licença de uso comercial.
  O Magnific MCP não tem busca de música de banco; usar a API Magnific Music (precisa de chave válida) ou
  Free Music Archive (ex.: Purrple Cat, lo-fi, CC BY 4.0: link `freemusicarchive.org/track/<handle>/stream/`).
  CC BY exige crédito na legenda do post: "Música: <faixa> – <artista> (CC BY 4.0)".
- `MUSIC_DB = 15`: música 15 dB abaixo da voz (LUFS integrado), ganho fixo, ducking leve (sidechain ratio 2),
  fade in 0.8 s / fade out 1.8 s. Presente, mas nunca disputa com a voz.

## Regras de ouro (resumo do manual)
1. **Fidelidade ao roteiro**: tudo que não serve ao roteiro sai. Improviso bom que acrescenta pode ficar — avise.
2. **Melhor take, não a última**: completa > fluida (sem tropeço) > energia/clareza > mais recente.
3. **Nunca corte no meio de palavra** e nunca deixe frase pela metade.
4. **Natural, não robótico**: preserve respiros curtos e pausas de ênfase; só mate silêncio morto.
5. **Uma ideia, uma vez**: nunca duas versões da mesma frase no corte final.
6. **Transparência**: diga o que cortou, o que ficou duvidoso e o que falta gravar.
