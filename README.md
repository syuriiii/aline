# aline

Edição dos Reels da Aline Guerra (nutricionista, fertilidade): decupagem, legenda amarela em itálico, B-rolls em tela dividida/cheia e música lo-fi.

## Estrutura

- `skill/decupagem-pro/` — skill de decupagem + estilo (transcrição, cortes, legendas, B-roll, conferência).
  - `scripts/refino.py` — regra fixa de qualidade: troca de tela dividida natural (animação "push"), altura do corte automática pela cabeça, B-roll alinhado ao início das frases.
  - `scripts/aparar_inicio.py` — começa o vídeo direto na primeira palavra.
  - `scripts/auditar.py` — acha voz sem legenda, gaguejos, retakes e palavras incertas.
- `projetos/projN/` — por vídeo: `config_CXXXX.py` (B-rolls, cortes, trocas de legenda), `trabalho/cortes_CXXXX.json` (frases escolhidas) e `decup/CXXXX.edl`.
- `scripts/` — atalhos usados na sessão (`run2.sh` renderiza+confere+apara, `finaliza.sh` gera folha de frames, `linhas.py` mostra a transcrição com tempos).
- `tools/` — utilitários antigos (render, busca de B-roll, folhas de contato).

## Fluxo por vídeo

1. `transcrever.py` → `preparar_decupagem.py` (mapa de frases)
2. `cortes_CXXXX.json` → `renderizar.py` → `palavras_cortes.py` (palavras + CUTS)
3. `auditar.py` → `gerar_chunks.py` → `config_CXXXX.py`
4. `estilo_reels.py config` → `conferir_estilo.py config` (tem que dar OK) → `aparar_inicio.py`

Mídia (brutos, decups, B-rolls, música, vídeos finais) não fica no repositório. Os configs apontam para a pasta de trabalho da sessão em `S`; troque `S` para a sua pasta de mídia.

## Status

Prontos (18): C6037–C6046, C6048, C6049, C6050, C6051, C6052, C6053, C6055, C6057.
C6047 é retake do C6046; C6054 (só equipe) e C6056 (tentativa incompleta) não viram vídeo.
Música: "Twilight Market" — Purrple Cat (CC BY 4.0).
