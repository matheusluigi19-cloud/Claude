---
tipo: referencia
data: 2026-11-30
tags: [aprendizado, referencias, reels, carrossel]
---

# Aprendizados de vídeos sobre criar com o Claude (2026-11-30)

Cinco vídeos do YouTube mandados para estudo. O principal foi o da Mariana Nunes. Transcrições e quadros ficaram em `C:\Users\User\Documents\videos\solara-estudo\` (só neste computador).

| Vídeo | Canal | Assunto |
|---|---|---|
| [Designs profissionais sem cara de IA](https://www.youtube.com/watch?v=H_EBvuFLyRE) (principal) | Mariana Nunes | Montar um design system a partir de referências e usar no Claude Design |
| [Editar vídeos com IA usando o Claude Code](https://www.youtube.com/watch?v=EIj7WPiKmOE) | Marcos Lemos | Editar vídeo gravado: transcrever, plano de edição, hyperframes, render |
| [Carrosséis virais com motion graphics](https://www.youtube.com/watch?v=TZg-PgSxm3M) | Felipe Borges | "Carrossel vivo": slides animados com som, 7 níveis de qualidade |
| [Carrosséis virais com Claude Code](https://www.youtube.com/watch?v=aRTcK7KR4W4) | Michael Szach | Referência, design system, guia de texto, depois virar skill |
| [Reels virais com Claude Code](https://www.youtube.com/watch?v=dTzkBlmcQZo) | Felipe Borges | Reels sem aparecer: estilo, roteiro, voz, efeitos, várias versões |

## A ideia que os cinco repetem
Pedido solto ("faz um carrossel azul") sai com cara de IA. O que muda o resultado é dar ao Claude **um estilo tirado de referências reais** e só depois pedir a peça. Os cinco chegam ao mesmo caminho: referências, guia de estilo, prévia, ajuste, e por fim guardar tudo numa skill para repetir.

## Vídeo principal: design system a partir de referências
1. Buscar referências de que gosta (Pinterest, Instagram, Dribbble) e tirar print. Escolher perfis que mantêm o mesmo estilo em todos os posts; um post solto não serve.
2. Mandar os prints ao Claude e pedir: "crie um design system baseado nesses posts, quero que fique igualzinho".
3. Pedir uma **prévia** antes de usar. O que sai: um arquivo de cores e fontes, as regras (o que fazer e o que não fazer), os elementos (etiquetas, stickers, blocos), os slides de referência remontados e uma imagem de prévia.
4. No Claude Design, criar o design system com essa pasta e escolher ele em cada peça nova.
5. Fotos quem manda é a pessoa; o Claude não inventa.
6. Ajuste dito **por número de card**: "no card 1 tire o pontilhado", "no card 7 afaste a palavra comenta da palavra página".

O estilo que ela montou era bem vivo: mais de uma fonte (uma de título forte, uma manuscrita, uma itálica), etiquetas de papel, stickers e texto por cima da foto.

## O que serve para a Solara
1. **Estilo próprio para os Reels, tirado de referências.** É a resposta para os testes recusados (fonte fina e engessada, cartão creme, "procure inovar"). Para Reels a Stephanie liberou mudar fonte e cores. Hoje o `reels-solara` usa o `DESIGN.md`, que nasceu do manual e é sóbrio. Caminho: juntar de 5 a 8 prints de Reels de que ela gosta (Usee Sirena e o que a `referencias-solara` trouxer), montar um guia de estilo dos Reels (fontes, cores, elementos, o que não fazer) com uma folha de amostra, ela aprova, e o `reels-solara` passa a seguir esse guia. Logo oficial e regras de texto continuam.
2. **Prévia das primeiras cenas antes do vídeo inteiro** (vídeo do Marcos). Se as 2 ou 3 primeiras cenas estão no estilo certo, o resto também estará. Evita refazer um Reels inteiro, como aconteceu nas versões 1 e 2.
3. **Plano de edição para vídeo gravado** (vídeo do Marcos). Para vídeos que a Stephanie grava (unboxing, loja, bastidores): transcrever, marcar onde entra cada texto, cortar pausas e trechos repetidos, mostrar o plano, só depois montar. Antes do final: ler cada texto da tela procurando erro e ouvir se nenhum corte pega o meio de uma palavra.
4. **Carrossel vivo** (vídeos do Felipe e do Michael). O mesmo carrossel aprovado em PNG pode ganhar uma versão com movimento leve (texto entrando, foto com zoom suave), um vídeo curto por slide. O Instagram aceita vídeo dentro do carrossel. Combina com a marca se o movimento for calmo; música ela escolhe no Instagram.
5. **Acervo do que ela aprovou.** Guardar as peças aprovadas numa pasta de referências que as skills olham antes de criar opções novas. Hoje o "Gosto da Stephanie" guarda isso só em texto.
6. **Três versões com ganchos diferentes** para o mesmo tema de Reels (vídeo do Felipe). Ela escolhe a abertura antes da montagem.
7. **Numerar cenas e slides na prévia**, para ela pedir ajuste por número ("na cena 2, sobe o texto"). O carrossel já tem o contador; nos Reels ainda não.
8. Narração: quando houver, oferecer 2 ou 3 vozes do VoiceStudio para ela ouvir e escolher.

## O que não serve
- Gerar imagens com IA (Replicate, Higgsfield e similares) para os slides: a marca usa só fotos reais das peças. Imagem gerada continua na regra do Magnific (só quando surgir pedido que precise).
- DaVinci Resolve Studio (pago): o hyperframes e o ffmpeg já montam e cortam aqui.
- Reels de notícia quente e nichos virais (finanças, tecnologia): não é o público da Solara.
- Excesso de efeito sonoro e "estímulo o tempo todo": vai contra o clima calmo da marca.
- Comunidades e cursos pagos anunciados nos vídeos.
- "Comenta PÁGINA que eu te mando": isca de comentário, fora das regras da marca.

## Possível depois
- Levar o `DESIGN.md` da Solara para o Claude Design como design system, para a Stephanie poder ajustar uma peça clicando, se um dia ela quiser mexer sozinha.
