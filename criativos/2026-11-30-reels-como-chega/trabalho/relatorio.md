SITUAÇÃO: PRÉVIA PRONTA

**Teste 1, "Como chega pra você", refação v3 (2026-11-30), estilo 7.4 (frase em arco para cima).**
A versão anterior (v2) está guardada em `anteriores/v2/`.

## Prévia
- Quadros: `_previa/previa-v3.jpg` (aos 1,6 s, 4,2 s, 6,2 s e 9,5 s).
- Rascunho em vídeo, para ver o ritmo e os cortes: `_previa/reels-rascunho-v3.mp4` (10 s, sem música, ainda sem o fecho).

**Perguntar à Stephanie:** "Essas são as primeiras cenas do teste 1, com a frase em arco (7.4). Aprova o jeito para eu seguir para o fecho?"

## O que tem na prévia
| Tempo | Vídeo (cortes secos, câmera parada) | Texto (cacau, em arco, na parede clara acima da ecobag) | Emojis |
|---|---|---|---|
| 0 a 2,9 s | a mão abre a ecobag deitada | "você pediu / uma peça." | 🐚 🌺 |
| 2,9 a 4,8 s | o saquinho sai da ecobag | "chegou: / uma ecobag," | 🌊 ✨ |
| 4,8 a 8,0 s | o zíper do saquinho abre | "chegou: / um saquinho com zíper," | |
| 8,0 a 10 s | a peça sai do saquinho | "chegou: / e a sua peça." | 🤍 |

## Acabamento (o que ela pediu nas recusas)
- Câmera travada: o vídeo foi estabilizado num quadro fixo, então a ecobag fica no centro e na mesma escala nos três cortes.
- Cortes secos no fim de cada gesto; sem rosto (a tomada do meio começa em 4,6 s do original, depois que o rosto sai).
- Sem cartão, sem faixa e sem escurecido atrás das frases. Frase com 58 px no mínimo, emojis do iPhone só do tema.
- Telefone da ecobag borrado em todos os quadros (conferi ampliado: não dá para ler nenhum número).
- Nada nos 250 px de cima nem nos 340 px de baixo.

## O que não está feito
- Fecho (logo + "Você é o seu padrão!" + chamada calma) ainda não entrou: vem depois que ela aprovar as primeiras cenas.
- Capa, legenda e o MP4 final.

## Como refazer
- Base em vídeo: `python ferramentas/reels/montar-base.py criativos/2026-11-30-reels-como-chega/trabalho/base.json`
- Textos e animação: `python criativos/2026-11-30-reels-como-chega/trabalho/montar.py` (gera `trabalho/reels/index.html`).
