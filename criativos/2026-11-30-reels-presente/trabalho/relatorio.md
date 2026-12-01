SITUAÇÃO: PRÉVIA PRONTA

**Teste 3, "Recado de Natal", refação v3 (2026-11-30), estilo 6.2 (rabisco à mão em azul do mar).**
A versão anterior (v2) está guardada em `anteriores/v2/`.

## Prévia
- Quadros: `_previa/previa-v3.jpg` (aos 1,5 s, 2,95 s, 4,2 s, 6,1 s e 7,5 s).
- Rascunho em vídeo: `_previa/reels-rascunho-v3.mp4` (7,8 s, sem música, ainda sem o fecho).

**Perguntar à Stephanie:** "Essas são as primeiras cenas do teste 3, com o rabisco à mão em azul (6.2). Aprova o jeito para eu seguir para o fecho?"

## O que tem na prévia
| Tempo | Vídeo (cortes secos, câmera parada) | Texto (à mão, azul do mar) |
|---|---|---|
| 0 a 4,4 s (um pouco lento) | a ecobag na banqueta, a mão pega a alça | "recado para quem vai / me dar presente de natal:" e, embaixo, um item por vez, riscado à mão: "meia", "kit de sabonete", "panetone, de novo 😅" |
| 4,4 a 6,5 s | a peça sai do saquinho | "este ano, só aceito / madame solara", com um círculo à mão em volta do nome e brilhos |
| 6,5 a 7,8 s | a peça na mão | "no meu tamanho, / por favor." |

- A lista troca um item por vez (em vez de ficar uma embaixo da outra) porque o espaço livre na parede, acima da ecobag, só cabe uma linha sem cobrir a peça.
- O 😅 veio do roteiro que ela aprovou. Se ela preferir ficar só nos emojis do tema, troco por 🌊.

## Acabamento
- Câmera travada: ecobag no centro e na mesma escala nos dois cortes. Sem cartão nem escurecido; letra azul fundo direto na parede clara.
- Telefone da ecobag borrado (conferido ampliado). Nada nos 250 px de cima nem nos 340 px de baixo.

## O que não está feito
- O fecho (logo + "Você é o seu padrão!"): depois que ela aprovar.
- Capa, legenda e o MP4 final.

## Como refazer
- Base: `python ferramentas/reels/montar-base.py criativos/2026-11-30-reels-presente/trabalho/base.json`
- Textos e animação: `python criativos/2026-11-30-reels-presente/trabalho/montar.py`
