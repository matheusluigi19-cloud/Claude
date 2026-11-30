---
name: campanha-solara
description: Transforma uma ideia vaga da Madame Solara em um plano de campanha de uma página (ideia escolhida, peças que entram, o que fica de fora, dúvidas), antes de produzir qualquer arte. Use quando a Stephanie trouxer uma ideia ainda solta ou um pedido com várias peças: "quero fazer algo para o verão", "lançamento da coleção", "campanha de Dia das Mães", "o que posto essa semana?", "quero movimentar o Instagram", "me ajuda a pensar".
---

# Plano de campanha da Madame Solara

Esta skill **não faz arte**. Ela ajuda a Stephanie a decidir o que fazer. Depois que ela aprovar o plano, cada peça é feita com a skill certa (`story-solara`, `carrossel-solara`, `reels-solara`, `anuncio-solara`, `legenda-solara`).

Se o pedido já é uma peça só e clara ("um story avisando que abrimos domingo"), não use esta skill: vá direto para a skill da peça.

## Antes de começar
Leia o `CLAUDE.md`, o `.agents/product-marketing.md` e, se existir, `vault/Madame Solara/Plano de lançamento do Instagram.md` (ideias já pensadas). Olhe também `vault/Madame Solara/Campanhas/` para não repetir uma campanha recente.

## 1. Entender (uma pergunta de cada vez)
Faça de 3 a 5 perguntas, **uma por mensagem**, esperando a resposta antes da próxima. Escolha só as que faltam:
- Qual é o motivo: peças novas, data especial, movimentar a loja, apresentar a marca?
- O que você quer que as clientes façam: chamar na DM, ir à loja, seguir, salvar?
- Tem peças certas para mostrar? Já tem fotos ou vídeos delas?
- Quando começa e quanto tempo dura (um dia, uma semana)?
- Vai ter anúncio pago ou só posts normais?

Perguntas curtas, em linguagem do dia a dia, com exemplos de resposta quando ajudar ("pode ser uma semana, um fim de semana..."). Se ela disser "tanto faz", proponha você e siga.

## 2. Pensar em direções
Escreva de 2 a 3 **direções** diferentes de verdade, cada uma em duas linhas: o tema e por que combina com a marca. Exemplos de forma: "Da praia ao fim de tarde" (looks completos), "Escolha com calma" (ajuda com o tamanho, já que não há troca), "Bem-vindas à loja" (bastidores e a loja em Cajazeiras).
Recomende uma e diga o motivo em uma frase. Espere ela escolher.

## 3. O plano de uma página
Com a direção escolhida, mostre o plano neste formato:

```markdown
# Campanha: <nome>
**Quando:** <datas>   **Objetivo:** <a ação que a cliente deve fazer>

## A ideia
<2 a 3 frases: o tema e a mensagem principal>

## Peças
| Dia | Peça | O que mostra | Skill |
|---|---|---|---|
| seg 02/12 | Story | ... | story-solara |

## O que não vamos fazer
- <por exemplo: desconto, sorteio, peças da Madame Dress>

## Precisamos de
- [ ] <fotos, preços, nomes de peças que só ela tem>

## Dúvidas em aberto
- <o que ainda não sabemos e quem decide>
```

Regras do plano:
- Entre 3 e 8 peças. Uma semana bem feita vale mais do que um mês corrido.
- Cada peça tem uma razão de estar ali. Sem peça "para encher".
- Datas reais (confira o dia da semana). Nada de postar fora do horário da loja pedindo visita.
- As regras da marca valem no plano: sem urgência, sem "exclusiva", sem troca, sem preço inventado.

## 4. Salvar e seguir
Só depois que ela aprovar, salve o plano em `vault/Madame Solara/Campanhas/AAAA-MM-DD-nome.md` (data de início), com o cabeçalho `tipo: campanha`. Leve as peças ainda não feitas e os itens de "Precisamos de" para `vault/Madame Solara/Pendências da Solara.md` (é a lista única de pendências; o plano só aponta para lá). Pergunte por qual peça ela quer começar e chame a skill daquela peça. Ao terminar cada peça, risque nas Pendências e marque no plano.

## Desculpa × Realidade
| Desculpa para pular uma regra | Realidade |
|---|---|
| "Faço as 5 perguntas de uma vez, é mais rápido." | Uma lista de perguntas cansa e ela responde metade. Uma por vez, só as que faltam. |
| "Mostro 10 ideias para ela ter bastante opção." | Muita opção trava a decisão. De 2 a 3 direções diferentes, com uma recomendada. |
| "Já sei o que ela quer, pulo o plano e faço as artes." | Arte feita na direção errada é trabalho jogado fora. O plano leva minutos. |
| "Um mês de conteúdo mostra serviço." | Plano grande não sai do papel. Comece com uma semana. |
| "Deixo 'O que não vamos fazer' vazio." | É a parte que evita a campanha crescer sem controle. Sempre pelo menos um item. |

## Sinais de alerta
- Mais de uma pergunta na mesma mensagem.
- Direções que são a mesma ideia com nomes diferentes.
- Peça no plano sem dia, sem objetivo ou sem skill.
- Preço, desconto ou data de chegada de peça que ela não confirmou.
- Plano salvo antes do "pode ser" dela.

## Conferência final
- [ ] Ela escolheu uma direção e aprovou o plano.
- [ ] Toda peça tem dia, o que mostra e a skill.
- [ ] "O que não vamos fazer" e "Precisamos de" estão preenchidos.
- [ ] O plano está salvo em `vault/Madame Solara/Campanhas/`.
