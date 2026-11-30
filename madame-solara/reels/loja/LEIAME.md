# Vídeos da loja

Três vídeos gravados na loja (IMG_5108, IMG_5109 e um segundo IMG_5108), só com o logo solto
(nome branco e sol dourado, com sombra), pequeno, embaixo e centralizado, desde o primeiro
quadro até o fim. Saem em `renders/` em 1080x1920, 30 fps, com o som original. Os originais não
estão no repositório.

Testes que saíram: selo e quadro creme (tampavam as peças) e a frase "venha conferir nossas peças
na Madame Dress!" em Montserrat branca (a cliente não gostou da fonte). A frase continua em
`sobreposicao.html` (`?camada=frase`), mas `montar.sh` não a usa.

O logo fica entre y 1360 e 1585, abaixo da área segura oficial do Reels (até y 1248), porque a
cliente pediu embaixo; pode ficar perto da legenda quando ela for longa.

Para refazer: `node exportar-camadas.js` (se mudar o texto em `sobreposicao.html`) e depois
`./montar.sh original.mov renders/saida.mp4`.

## IMG_5134

`renders/madame-solara-loja-4.mp4`: só o logo, igual aos outros (`./montar.sh original.mov renders/madame-solara-loja-4.mp4`).

## Biquínis por R$ 76,00 (IMG_5110)

`renders/madame-solara-biquinis-76.mp4`: versão escolhida. Frase "biquínis por apenas R$76,00!"
em Josefin Sans negrito, branca, reta, 64 px, quebrando depois de "apenas", como o texto do
próprio Instagram que a cliente mandou de modelo; logo embaixo, igual aos outros.
`renders/madame-solara-biquinis-so-logo.mp4`: só o logo.

Testes que saíram: texto curvado em Instrument Serif, DM Serif Display, Fraunces, Gloock, Abril
Fatface, Noto Serif Display, Bodoni Moda, Cormorant Garamond; texto reto grande em Libre
Baskerville, Prata, Tenor Sans e Josefin Sans, em branco e nas cores do logo
(`renders/biquinis-76-fontes-e-cores.jpg`). A cliente escolheu a Josefin Sans branca, menor.

O bloco é desenhado por `texto-curvado.html` e curvado por `texto_curvado.py <cor> [fonte] [reto|ig]`, que
gera `assets/camada-curvado-<fonte>-<cor>[-reto|-ig].png` (texto e logo juntos). A versão final é
`python3 texto_curvado.py branco josefin ig`.

## Triconjunto (IMG_5114)

`renders/madame-solara-triconjunto.mp4`: só o logo, como nos outros três vídeos da loja
(`./montar.sh original.mov renders/madame-solara-triconjunto.mp4`).

A frase "Triconjunto disponível no marrom e off white" foi testada e saiu: primeiro em Imperial
Script + Italiana (azul, dourado e branco), depois em DM Serif Display, Cinzel, Marcellus e
Cormorant Garamond. As opções continuam em `triconjunto.html` (`?cor=` e `?fonte=`), gerando a
camada com `exportar-triconjunto.js`, caso a frase volte.

## Fotos

`fotos/madame-solara-saida-preta.png`: foto do provador (IMG_4225) com o logo colorido oficial
(nome azul, sol dourado), 250 px de largura, embaixo à direita, dentro de um único ladrilho branco do piso (sem passar por cima das juntas nem do tripé),
no tamanho original da foto (1448x2576). A cliente pediu o logo azul e no canto; a primeira versão
usava o logo branco dos vídeos, centralizado.

`fotos/madame-solara-biquini-azul.png`: biquíni azul no cabide (IMG_4246) com o logo colorido
(nome azul, sol dourado) centralizado embaixo, na faixa de parede livre abaixo do cabide, no
tamanho original da foto (1450x2576).

`fotos/madame-solara-trio-gold.png` (IMG_4250) e `fotos/madame-solara-preto-gold.png` (IMG_4251):
logo todo branco (`logo-vertical-branco.png` da identidade visual), com sombra suave, centralizado
no alto, sobre a parede, no tamanho original das fotos (1450x2576).

`fotos/madame-solara-saida-marrom-azul.png` e `-branco.png` (IMG_4273): teste de cor do logo.
O azul (logo colorido) fica no alto do arco creme, acima da cabeça, porque sobre a parede lilás
ele quase sumia; o branco (com sombra) fica no alto, centralizado, sobre a parede lilás.
