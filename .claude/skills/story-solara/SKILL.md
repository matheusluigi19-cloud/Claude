---
name: story-solara
description: Stories de imagem (1080x1920, PNG) da Madame Solara. Use quando a Stephanie pedir um story, aviso, comunicado, "loja aberta", horário, novidade, chegada de peça, enquete em arte, capa de destaque ou qualquer arte vertical estática para o Instagram.
---

# Story da Madame Solara

Story de imagem, 1080 × 1920, PNG. Para story em vídeo, use `reels-solara`. Para a legenda ou o texto de um story com enquete, combine com `legenda-solara`.

## Antes de começar
1. Leia o `CLAUDE.md`, `.agents/product-marketing.md` (tom e dados da loja), `DESIGN.md` (cores e fontes) e `ferramentas/checklist-marca.md`.
2. Confirme o que falta, em uma pergunta curta e simples: o texto principal, a data, e se tem foto. Não invente preço, prazo nem promoção.
3. Se houver foto, ela vem da Stephanie. Peça o arquivo se não estiver na conversa.

## Passo a passo
1. **Pasta da peça:** `criativos/AAAA-MM-DD-nome-curto/` (data de hoje, nome em minúsculas com hífen), com `trabalho/` dentro.
2. **Opções:** copie `ferramentas/modelos/story.html` para `trabalho/opcao-a.html`, `opcao-b.html` e `opcao-c.html`, e faça 3 caminhos visuais diferentes de verdade, por exemplo:
   - A: fundo creme, estampa de sóis dourada, título grande (o modelo).
   - B: fundo Azul Solara com logo branco e texto Marinho.
   - C: foto em tela cheia (se houver) com faixa creme para o texto, ou fundo Azul Fundo com texto creme.
   Use só os elementos de `madame-solara/identidade-visual/logos-e-elementos/` e `madame-solara/site/assets/sol.svg`.
3. **Confira as áreas seguras:**
   `python ferramentas/renderizar.py criativos/<peça>/trabalho/opcao-a.html --so-previa --guias`
   Nada de texto importante nas faixas vermelhas. Depois gere a prévia limpa das três opções:
   `python ferramentas/renderizar.py criativos/<peça>/trabalho/opcao-*.html --so-previa`
4. **Olhe a prévia você mesmo** (abra `_previa/previa.jpg` com a ferramenta de leitura de imagem) e passe o `checklist-marca.md`. Corrija o que falhar.
5. **Mostre a prévia** à Stephanie (envie `previa.jpg`) e pergunte qual ela prefere ou o que mudar.
6. **Ajustes:** mude só o que ela pediu, gere a prévia de novo, mostre.
7. **Final:** quando ela aprovar, renderize só a escolhida com o nome da peça:
   `python ferramentas/renderizar.py criativos/<peça>/trabalho/opcao-b.html --nome story`
   O PNG sai em `criativos/<peça>/story.png`. Mova as opções descartadas para `anteriores/` se quiser guardá-las.
8. **Entrega:** envie o PNG e diga em uma frase onde ele está.

## Boas práticas de story
- Uma mensagem por story. Título com até 6 palavras; texto de apoio com até 12.
- Título em Italiana a partir de 120 px; texto em Work Sans a partir de 40 px (story é lido no celular, rápido).
- Saudação da marca quando couber: "Oi, madames!", "Bem-vindas, madames!".
- Sequência de stories (por exemplo, 3 telas de um aviso): faça um HTML com vários `<section class="slide">` (como no modelo de carrossel) e renderize com `--formato story`; sai `story-01.png`, `story-02.png`...
- Capa de destaque: o padrão já existente está em `madame-solara/destaques/` (ícone creme sobre Azul Solara). Siga o mesmo desenho.

## Desculpa × Realidade
| Desculpa para pular uma regra | Realidade |
|---|---|
| "É só um aviso rápido, faço direto o final." | Prévia sempre. Um aviso errado no ar pesa mais do que um minuto de espera. |
| "Uma opção boa basta, três é exagero." | Em story novo, são 3 caminhos diferentes de verdade. Três cores do mesmo layout não contam. |
| "O texto ficou grande, desço um pouco para a faixa de baixo." | A faixa de baixo fica coberta pela barra de resposta. Corte texto em vez disso. |
| "Ela não mandou o horário, uso o da loja." | Só se o story for sobre o horário normal da loja. Horário especial (feriado, evento) precisa ser confirmado com ela. |
| "Já conferi o HTML, não preciso olhar a imagem." | O que vale é o PNG. Abra a prévia e olhe antes de mostrar. |

## Sinais de alerta
- Texto branco sobre Azul Solara ou Azul Logo.
- Algo importante nas faixas vermelhas da prévia com `--guias`.
- Mais de uma mensagem na mesma tela, ou título com mais de 6 palavras.
- Fonte que não é Italiana nem Work Sans (sinal de que a fonte não carregou).
- Dourado preenchendo um bloco, um botão ou um fundo.

## Conferência final (só marque com a prova na mão)
- [ ] Abri a prévia e olhei cada opção (não só o código).
- [ ] Renderizei com `--guias` e nada importante caiu nas faixas.
- [ ] Passei o `ferramentas/checklist-marca.md` inteiro.
- [ ] O PNG final tem 1080 × 1920 (a saída do `renderizar.py` mostra o tamanho ao lado de cada arquivo).
- [ ] Disse à Stephanie onde está o arquivo, em linguagem simples.
