SITUAÇÃO: PRÉVIA PRONTA

**Teste 3, "Recado de Natal", refação v3 (2026-11-30), estilo 6.2 (rabisco à mão em azul do mar).**
Roteiro da v2 mantido (ela gostou dele); refeito só o acabamento. A v2 está guardada em `anteriores/v2/`.

## Prévia
- Quadros: `_previa/previa-v3.jpg` (aos 1,5 s, 2,95 s, 4,2 s, 4,6 s, 6,1 s e 7,6 s).
- Rascunho em vídeo: `_previa/reels-rascunho-v3.mp4` (7,8 s, 1080 × 1920, 30 fps, sem som, ainda sem o fecho).

**Perguntar à Stephanie, uma coisa por vez:**
1. "Esse é o começo do recado de Natal, com a letra à mão em azul. Aprova para eu fazer o final?"
2. "Esse vídeo vai ter narração, uma voz lendo o recado, ou fica só com a música que você escolher no Instagram?"

## Cena por cena (roteiro da v2)
| Tempo | Vídeo (câmera parada, ecobag no centro) | Texto (à mão, azul do mar, na parede clara) |
|---|---|---|
| 0 a 4,4 s | a ecobag na banqueta, a mão pega a alça (um pouco lenta) | "recado para quem vai / me dar presente de natal:" e, embaixo, um item por vez, riscado à mão: "meia", "kit de sabonete", "panetone, de novo 😅" |
| 4,4 a 4,8 s | fusão suave para a peça saindo | |
| 4,4 a 6,5 s | a peça sai do saquinho | "este ano, só aceito / madame solara", com um círculo à mão em volta do nome e brilhos |
| 6,7 a 7,8 s | a peça na mão | "no meu tamanho, / por favor." |
| depois | fecho | logo + "Você é o seu padrão!" |

## O que mudou no acabamento (o que ela reclamou na v2)
- **Sem gradiente nem cartão** atrás do texto: letra azul fundo direto na parede clara.
- **Fonte cheia, de mão:** Caveat em negrito, no lugar da Italiana fina.
- **Corte suave:** fusão de 0,4 s, sem escurecer, com a câmera travada (a ecobag não se mexe).
- **Vídeo centralizado:** estabilizado num quadro fixo; ecobag no centro e do mesmo tamanho nos dois trechos.
- A lista troca um item por vez no mesmo lugar (na v2 ficava uma embaixo da outra), porque acima da ecobag só cabe uma linha sem cobrir a peça. Cada item é riscado à mão antes de sair.

## Pontos para ela decidir
- O 😅 veio do roteiro da v2. Se ela preferir ficar só nos emojis do tema (praia, mar, sol), troco por 🌊.

## O que conferi
- Quadros de cada cena, inclusive no meio da fusão (4,6 s): ecobag parada, círculo à mão sem cortar o nome nem encostar na linha de cima, nada nos 250 px de cima nem nos 340 px de baixo.
- Telefone da ecobag: recortes ampliados do rascunho em 5 instantes; nenhum número dá para ler. Sem rosto.
- Rascunho no ffprobe: 1080 × 1920, 30 fps, 7,83 s.

## O que não está feito
- Fecho, capa, legenda e o MP4 final: depois da aprovação.

## Como refazer
- Base: `python ferramentas/reels/montar-base.py criativos/2026-11-30-reels-presente/trabalho/base.json`
- Textos e animação: `python criativos/2026-11-30-reels-presente/trabalho/montar.py`
