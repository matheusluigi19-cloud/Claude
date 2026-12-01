SITUAÇÃO: PRÉVIA PRONTA

**Teste 1, "Você pediu uma peça... Sim, madame.", refação v3 (2026-11-30), estilo 7.4 (frase em arco para cima).**
Roteiro da v2 mantido (ela gostou dele); refeito só o acabamento. A v2 está guardada em `anteriores/v2/`.

## Prévia
- Quadros: `_previa/previa-v3.jpg` (aos 1,5 s, 2,7 s, 3,8 s, 5,4 s, 7,1 s, 8,4 s e 10,2 s).
- Rascunho em vídeo, para ver o ritmo e as fusões: `_previa/reels-rascunho-v3.mp4` (10,6 s, 1080 × 1920, 30 fps, sem som, ainda sem o fecho).

**Perguntar à Stephanie, uma coisa por vez:**
1. "Esse é o começo do 'Você pediu uma peça', com a frase em arco. Aprova para eu fazer o final?"
2. "Esse vídeo vai ter narração, uma voz calma lendo as frases, ou fica só com a música que você escolher no Instagram?"

## Cena por cena (roteiro da v2)
| Tempo | Vídeo (câmera parada, ecobag no centro) | Texto (cacau, em arco, na parede clara) | Emojis |
|---|---|---|---|
| 0 a 2,7 s | a mão abre a ecobag deitada | "você pediu / uma peça." | 🐚 🌺 |
| 2,5 a 2,9 s | fusão suave para o saquinho | | |
| 2,8 a 7,6 s | saquinho, zíper abrindo; fusão em 5,9 a 6,3 s; a peça sai | a lista cresce: "chegou: uma ecobag," / "saquinho com zíper," / "e a sua peça." | 🌊 ✨ |
| 7,75 a 9,1 s | a peça sai do saquinho (um pouco lenta) | "tudo isso / por uma peça só?" | |
| 9,3 a 10,6 s | a peça na mão, com a etiqueta da Solara | "sim, madame." (grande) | 🤍 |
| depois | fecho | logo + "Você é o seu padrão!" + chamada calma | |

## O que mudou no acabamento (o que ela reclamou na v2)
- **Sem gradiente nem cartão** atrás do texto: letra escura direto na parede clara, acima da ecobag.
- **Fonte mais cheia:** Libre Caslon Condensed em peso 600, no lugar da Italiana fina.
- **Cortes suaves:** fusão de 0,4 s entre as tomadas, sem escurecer. Como a câmera está travada, a ecobag não se mexe na fusão; só a mão e o saquinho mudam.
- **Vídeo centralizado:** o vídeo foi estabilizado num quadro fixo; a ecobag fica no centro e do mesmo tamanho do começo ao fim.
- A lista cresce uma linha por vez, como na v2. "chegou:" abre a primeira linha para caber tudo acima da ecobag sem encostar nas alças.

## O que conferi
- Quadros de cada cena, inclusive no meio das fusões (2,45 a 2,9 s e 5,95 a 6,25 s): a ecobag não pula, nada encosta nas alças, nada nos 250 px de cima nem nos 340 px de baixo.
- O acento de "zíper" aparece (numa tentativa anterior, com as linhas mais juntas, o "g" de "ecobag" cobria o acento).
- Telefone da ecobag: recortes ampliados do rascunho em 6 instantes; nenhum número dá para ler. Sem rosto.
- Rascunho no ffprobe: 1080 × 1920, 30 fps, 10,63 s.

## O que não está feito
- Fecho, capa, legenda (a da v2 serve de base) e o MP4 final: depois da aprovação.

## Como refazer
- Base em vídeo: `python ferramentas/reels/montar-base.py criativos/2026-11-30-reels-como-chega/trabalho/base.json`
- Textos e animação: `python criativos/2026-11-30-reels-como-chega/trabalho/montar.py` (gera `trabalho/reels/index.html`).
