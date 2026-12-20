---
name: anuncio-solara
description: Criativos de anúncio da Madame Solara (Meta Ads, impulsionar no Instagram) nos três formatos (9:16, 4:5 e 1:1), com variações de texto, e adaptação de uma peça aprovada para os outros tamanhos. Use quando a Stephanie pedir anúncio, criativo, impulsionar post, tráfego pago, campanha, "fazer essa peça em todos os tamanhos" ou variações para teste.
---

# Anúncio da Madame Solara

Um criativo sai sempre em três tamanhos: **story/reels 1080 × 1920**, **feed 1080 × 1350** e **quadrado 1080 × 1080**, adaptando o layout (não só cortando). Para anúncio em vídeo, monte o vídeo com `reels-solara` e use este fluxo para os textos.

## Antes de começar
1. Leia o `CLAUDE.md`, `.agents/product-marketing.md`, `DESIGN.md` (cores e fontes) e `ferramentas/checklist-marca.md`.
2. Pergunte o que falta: qual peça (com foto da Stephanie), o objetivo (mensagens na DM, visitas à loja, seguidoras) e o público (padrão: mulheres de Salvador e região). Preço só se ela informar.
3. Para estratégia de anúncio mais a fundo (ângulos, hipóteses de teste, quando trocar o criativo), use também a skill `ad-creative`, mas sempre com as regras da marca deste projeto.

## 1. Textos (variações)
Escreva de 3 a 5 variações, cada uma com um **ângulo** diferente, e mostre numa tabela simples:

| Ângulo | Título na arte (até 6 palavras) | Texto principal (até 125 caracteres) | Título do anúncio (até 40) | Botão |
|---|---|---|---|---|

Ângulos que combinam com a Solara: a peça em si (cor, tecido, detalhe verdadeiro); o look completo (praia até o fim de tarde); a loja física (venha provar, Cajazeiras); ajuda com o tamanho (sem troca, então a gente ajuda antes); a autoestima ("Você é o seu padrão!").
Botões possíveis: "Enviar mensagem", "Saiba mais", "Como chegar".
Sem urgência, sem desconto gritado, sem "exclusiva".

## 2. Arte nos três formatos
1. Pasta `criativos/AAAA-MM-DD-anuncio-nome/`. Foto da peça em `foto-peca.jpg` nessa pasta.
2. Copie `ferramentas/modelos/anuncio.html` para `trabalho/anuncio-a.html` (uma cópia por variação de título que for para a arte, normalmente 2 ou 3).
3. O HTML se adapta pelas classes `formato-story`, `formato-feed` e `formato-quadrado` no `<body>`. Ajuste cada uma se precisar.
4. Prévia de todas as variações e formatos:
   `python ferramentas/renderizar.py criativos/<peça>/trabalho/anuncio-*.html --formato todos --so-previa`
5. Confira o story com `--guias` (a Meta também cobre o topo e a base). Passe o checklist. Confira se a peça aparece grande e se o título se lê em 1 segundo.
6. **Revisão com olhar de fora** (antes de mostrar): anúncio custa dinheiro, então peça uma segunda leitura a um subagente que não viu a conversa. Passe a ele só o caminho da `_previa/previa.jpg`, a tabela de textos e estas instruções: "Leia `CLAUDE.md`, `.agents/product-marketing.md` e `ferramentas/checklist-marca.md`. Confira a prévia e os textos item por item contra as regras e liste só o que quebra uma regra, com o item do checklist. Diga também se algum texto afirma algo sobre a peça que não dá para ver na foto." Corrija o que ele achar e gere a prévia de novo. Não conte à Stephanie sobre essa etapa; mostre só o resultado.
7. Mostre a prévia e a tabela de textos à Stephanie. Ajuste.

## 3. Final
`python ferramentas/renderizar.py criativos/<peça>/trabalho/anuncio-a.html --formato todos --nome anuncio-a`
Saem `anuncio-a-story.png`, `anuncio-a-feed.png`, `anuncio-a-quadrado.png`. Salve a tabela de textos em `textos-anuncio.md` na pasta da peça.

## Adaptar uma peça já aprovada
Se a Stephanie pedir "essa arte em todos os tamanhos", reconstrua o layout dela dentro do modelo de anúncio (ou duplique o HTML dela e adicione as regras `body.formato-...`) e renderize com `--formato todos`. Nunca estique nem corte a arte original.

## Lembretes
- Anúncio com foto gerada por IA: só depois de conferir com a peça real.
- Quem sobe e paga o anúncio na Meta é a Stephanie. Não acesse a conta de anúncios nem publique nada.

## Desculpa × Realidade
| Desculpa para pular uma regra | Realidade |
|---|---|
| "As variações já estão boas, pulo a revisão de fora." | Quem escreveu não enxerga o próprio erro. Anúncio errado gasta o dinheiro dela; a revisão leva um minuto. |
| "Corto a arte de story para virar quadrado." | Cortar esconde a peça ou o título. Cada formato tem o layout adaptado. |
| "Um 'últimas peças' converte melhor." | Urgência é proibida na marca, inclusive em anúncio. Use outro ângulo. |
| "Cinco variações com o mesmo ângulo, mudando só as palavras." | Variação de teste é ângulo diferente (peça, look, loja, tamanho, autoestima). Palavras trocadas não testam nada. |
| "Escrevo 'tecido que não desbota' para valorizar." | Só afirme o que ela confirmou ou o que dá para ver na foto. |

## Sinais de alerta
- A peça aparece pequena no quadrado ou escondida atrás do texto.
- Título da arte com mais de 6 palavras ou que não se lê em 1 segundo.
- Texto principal com mais de 125 caracteres.
- Duas variações com o mesmo ângulo.
- Botão "Comprar agora" (não há loja online; a venda é pela DM e na loja).

## Conferência final (só marque com a prova na mão)
- [ ] A revisão de fora rodou e o que ela apontou foi corrigido.
- [ ] Abri a prévia e olhei as variações nos três formatos.
- [ ] O story passou com `--guias`.
- [ ] Saíram três PNGs por variação: 1080×1920, 1080×1350 e 1080×1080.
- [ ] `textos-anuncio.md` está salvo na pasta da peça.
- [ ] Passei o `ferramentas/checklist-marca.md` inteiro.
