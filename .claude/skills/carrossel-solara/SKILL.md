---
name: carrossel-solara
description: Carrosséis e posts de feed do Instagram (1080x1350, 4:5, PNG) da Madame Solara, com a legenda. Use quando a Stephanie pedir carrossel, post com vários slides, post de dica, "como escolher o tamanho", cuidados com o biquíni, apresentação da marca, lançamento de peças por categoria, "da praia ao fim de tarde", ou um post de feed de uma imagem só (carrossel de 1 slide).
---

# Carrossel da Madame Solara

Slides de 1080 × 1350 (4:5), PNG, um por slide. Também serve para post de imagem única. As referências que inspiraram esta estrutura estão em `vault/Madame Solara/Referências de criativos (TikTok).md`, e ideias de posts prontos em `vault/Madame Solara/Plano de lançamento do Instagram.md`.

## Antes de começar
1. Leia o `CLAUDE.md`, `.agents/product-marketing.md` (voz), `DESIGN.md` (cores e fontes) e `ferramentas/checklist-marca.md`.
2. Descubra o tema e o objetivo (ensinar, mostrar peças, apresentar a loja). Se faltar dado real (medidas, nomes das peças, preço), pergunte; não invente.

## 1. Roteiro primeiro (texto, sem arte)
Escreva o roteiro e mostre à Stephanie **antes** de desenhar. Estrutura:

1. **Capa:** uma frase só que faz parar de rolar. Até 8 palavras. Pode ter uma palavra de destaque em azul. Exemplos de forma: uma promessa calma ("O biquíni certo começa pela medida"), uma pergunta ("Biquíni ou maiô?"), um convite ("Da praia ao fim de tarde").
2. **O ponto:** a dúvida ou o desejo da cliente, em 1 a 2 frases.
3. **Resposta:** de 1 a 5 slides, **um assunto por slide**: título curto + até 25 palavras.
4. **Final:** chamada calma ("Chame na DM", "Venha provar na loja", "Salve para consultar depois") e a assinatura "Você é o seu padrão!".

Entre 4 e 8 slides no total. Nada de urgência nem isca de comentário ("comenta X que eu mando").
Junto com o roteiro, escreva a legenda seguindo `legenda-solara`.

## 2. Arte
1. Pasta `criativos/AAAA-MM-DD-nome-curto/trabalho/`. Copie `ferramentas/modelos/carrossel.html` para `trabalho/carrossel.html`.
2. Cada slide é um `<section class="slide ...">`. Repita o bloco de conteúdo quantas vezes precisar. O contador "2/6" é automático (`<span class="contador">`).
3. Varie o fundo com intenção: capa em creme, conteúdo em parede, final em Azul Solara (texto Marinho, logo branco). Fotos da Stephanie entram como `<img>` ou fundo com o campo de cor clara atrás.
4. Prévia:
   `python ferramentas/renderizar.py criativos/<peça>/trabalho/carrossel.html --formato feed --so-previa`
5. Olhe a `_previa/previa.jpg` você mesmo, passe o checklist, corrija. Confira se a capa funciona sozinha, pequena, no meio do feed.
6. Na primeira vez de um tema novo, ofereça 2 caminhos de capa (por exemplo, creme com sol x azul com logo) duplicando o HTML em `carrossel-b.html`.
7. Mostre a prévia à Stephanie. Ajuste o que ela pedir.

## 3. Final
`python ferramentas/renderizar.py criativos/<peça>/trabalho/carrossel.html --formato feed --nome carrossel`
Saem `carrossel-01.png`, `carrossel-02.png`... na pasta da peça. Salve a legenda em `legenda.txt` na mesma pasta. Entregue os arquivos e diga onde estão.

## Boas práticas
- Título dos slides em Italiana a partir de 80 px; texto em Work Sans a partir de 36 px.
- No máximo 3 linhas de título e 4 de texto por slide. Se não couber, divida em dois slides.
- A capa promete, os slides cumprem, o final convida. Cada slide precisa fazer sentido sozinho.
- Post de imagem única: um só `<section class="slide">`; sai `carrossel.png`. Renomeie com `--nome post`.
- Precisa do mesmo conteúdo em story? Use `anuncio-solara` ou refaça o layout com `--formato story`; não estique a arte 4:5.

## Desculpa × Realidade
| Desculpa para pular uma regra | Realidade |
|---|---|
| "O tema é simples, já desenho direto." | Roteiro primeiro. Mudar texto depois da arte pronta custa o dobro, e é no roteiro que ela decide se o post faz sentido. |
| "Cabe mais um parágrafo nesse slide." | Mais de 4 linhas de texto vira um slide que ninguém lê. Divida em dois. |
| "Não sei as medidas, coloco uma tabela padrão de P, M e G." | Medida inventada vira problema real, porque não há troca. Pergunte ou deixe `[a preencher]`. |
| "Um 'comenta EU que eu mando' aumenta o alcance." | Isca de comentário não combina com a marca. A chamada é calma: DM, loja ou salvar. |
| "A capa está bonita em tamanho grande." | A capa é vista pequena, no meio do feed. Confira a prévia em tamanho reduzido. |

## Sinais de alerta
- Slide que só faz sentido lendo o anterior.
- Capa com mais de 8 palavras ou sem um motivo claro para abrir.
- Todos os slides com o mesmo fundo (fica monótono) ou cada um com uma cor diferente (fica sem unidade).
- Número, medida ou preço que não veio da Stephanie.
- Contador "N/total" errado (sinal de slide sobrando ou faltando no HTML).

## Conferência final (só marque com a prova na mão)
- [ ] A Stephanie aprovou o roteiro antes da arte.
- [ ] Abri a prévia e olhei todos os slides, inclusive a capa em tamanho pequeno.
- [ ] Renderizei com `--formato feed` e os PNGs têm 1080 × 1350.
- [ ] O número de PNGs é igual ao número de slides do roteiro.
- [ ] Passei o `ferramentas/checklist-marca.md` inteiro, nos slides e na legenda.
- [ ] `legenda.txt` está salva na pasta da peça.
