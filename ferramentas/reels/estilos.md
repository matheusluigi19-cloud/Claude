# Estilos dos Reels da Madame Solara

O que vale para todo Reels (acabamento fixo), os estilos de texto que a Stephanie aprovou (cardápio) e como eles se revezam (rodízio). Aprovado por ela em 2026-11-30. A história completa, com todas as amostras e as fontes de inspiração, está em `criativos/2026-11-30-estilo-reels/trabalho/estilo-reels.md`.

**A ideia:** a Stephanie **não quer um estilo único** ("ela quer coisas diferentes toda vez, ideias novas, mas boas"). Cada Reels usa um estilo diferente dos últimos; o que se repete é só o acabamento.

**Exceção dos Reels** (autorizada em 2026-11-30): "Para os reels a fonte e algumas cores podem ser diferentes, precisamos mudar bastante." Nos Reels valem as fontes e as cores deste arquivo, fora do Italiana/Work Sans e da paleta. Continuam valendo: o logo oficial (só no fecho, nunca redesenhado) e todas as regras de texto da marca (sem urgência, sem troca, nada inventado, sem telefone, sem "exclusiva" ou "autoral", sem travessão).

## 1. Acabamento fixo (todo Reels, em qualquer estilo)

### Cortes e enquadramento (o que mais pesou nas recusas dela)
- **Câmera parada.** A peça, a ecobag ou a caixa fica **no centro** e **na mesma escala** do começo ao fim.
- **Um recorte só para o vídeo inteiro.** Se for preciso cortar a imagem (tirar o telefone da ecobag, um rosto), o mesmo recorte vale para todas as tomadas, para o centro não pular.
- **Corte só no fim de um gesto:** quando a mão sai do quadro, quando a peça já saiu do saquinho, quando a ecobag fecha.
- **Corte suave, nada brusco** (pedido dela, 2026-11-30): fusão curta de 0,3 a 0,5 s entre as tomadas, sem escurecer e sem efeito de transição. Com a câmera travada e o mesmo enquadramento, a fusão quase não se nota.
- 0 a 5 cortes em 10 a 20 s. Tomadas de 2 a 6 s; nada com menos de 1,5 s.
- Pular trechos com rosto ou câmera tremida.
- **Ferramenta:** `python ferramentas/reels/montar-base.py criativos/.../trabalho/base.json` faz tudo isso de uma vez: trava a câmera num quadro de referência (tira o balanço da mão), mantém o mesmo recorte e a mesma escala em todas as tomadas, corta seco, deixa trechos em câmera lenta e borra o telefone impresso na ecobag por janelas de tempo. O formato do `base.json` está no começo do script; os três testes de 2026-11-30 têm exemplos prontos. Depois de remontar, confira a hora do `base.mp4` e um recorte ampliado de onde estava o telefone.

### Texto
- **Sem cartão e sem escurecido** atrás da frase (ela recusou os dois). A leitura vem da própria letra: escura sobre parte clara, creme com sombra curta sobre parte escura. Única exceção que ela escolheu: as faixas do 13.1.
- A frase vai na **parte mais lisa do quadro, perto do centro**. Nunca por cima do QR code; de preferência longe da estampa da ecobag.
- Até 8 palavras por tela, 1 a 2 linhas. Tempo de leitura: 1 s a cada 3 palavras, mínimo 2 s.
- Tamanho mínimo: frase 58 px; letra à mão 76 px; nada abaixo de 40 px.
- **Nada de letra fina** em frase sobre vídeo: sem a Italiana (ela achou "muito fina e engessada"). A Italiana só aparece dentro do logo oficial.
- Nada de texto nos 250 px de cima nem nos 340 px de baixo.

### Elementos: só do tema (regra dela)
Todo emoji, adesivo, desenho, traço ou forma é de **praia, mar, luz, sol ou do universo feminino**: concha, onda, sol, estrela-do-mar, hibisco, peixinho tropical, brilho de luz, coração, laço. Nada de estrela comum, cruzinha, zigue-zague, seta reta ou etiqueta com cara de preço.

### Emoji
- Sempre o desenho do iPhone: `assets/emoji/` (ela autorizou baixar, 2026-11-30). 1 a 3 por tela; no estilo 7, 2 a 4 pequenos (55 a 95 px), soltos em volta da frase.

### Movimento
- Entradas calmas (0,5 a 0,9 s, `power2.out` ou `power3.out`): subir 20 a 40 px e aparecer, palavra por palavra, traço que se desenha.
- Nada de tremer, girar, piscar, texto voando ou zoom rápido.
- A frase do gancho já está na tela no primeiro meio segundo. Logo só no fecho.

### Fecho (2 a 3 s)
Fundo creme, logo oficial, "Você é o seu padrão!" na fonte do estilo do vídeo e chamada calma ("Chame na DM"). Pronto no `estilos.css` (`.fecho-reels` + a classe do estilo).

### O que não fazer
Cartão ou caixa creme/branca atrás da frase; gradiente ou escurecido no vídeo; fonte fina; vídeo torto, fora do centro ou mudando de tamanho entre cortes; corte no meio de gesto, tomada curtinha, fusão escura; texto no QR code ou na estampa; telefone da ecobag aparecendo; emoji que não seja do iPhone; elemento fora do tema; copiar frase, arte ou música de outro perfil; urgência; **repetir o estilo dos últimos 3 Reels**.

## 2. Cardápio aprovado

Os números são os do PDF em que ela escolheu (`criativos/2026-11-30-estilo-reels/_previa/cardapio-escolhidos-e-novos.pdf`). Para usar: `<link rel="stylesheet" href="assets/estilos.css">` e a classe do estilo na cena. Desenhos prontos em `ferramentas/reels/desenhos.py`.

| Nº | Estilo | Classe | Combina com |
|---|---|---|---|
| 2.2 | Editorial nas cores do mar, **tudo em minúsculo** | `e2-2` | mostrar detalhe (etiqueta, amarração, tecido), com nota à mão apontando |
| 6.2 | Rabisco à mão em azul do mar | `e6-2` | bastidores, "embalando com carinho", listas riscadas |
| 7.1 | Adesivos de verão: letra alta e estreita, emojis de praia em volta | `e7` | frases mais longas e com personalidade, céu, praia, tecido |
| 7.4 | O 7.1 com a frase em **arco para cima** | `e7` + `frase_curva(arco)` | igual ao 7.1, com mais graça |
| 7.6 | O 7.1 com a frase em **onda leve** | `e7` + `frase_curva(onda)` | igual ao 7.1, clima de mar |
| 8.3 | Serifa pequena em cima, palavra grande escrita à mão | `e8-3` | apresentar a loja ou a peça, rituais, "regras" |
| 13.1 | Faixas de maré azuis (cor atrás de cada palavra: exceção dela) | `e13-1` | narração, aviso, frase dita palavra por palavra |

Ficaram de fora (ela viu e não escolheu): 1.x, 2.1, 2.3, 3.x, 4.x, 5.x, 6.1, 6.3, 7.2, 7.3, 7.5, 7.7 a 7.9, 8.1, 8.2, 9.x a 12.x, 13.2, 13.3. Continuam no guia como ideia, sem aprovação.

### 2.2 Editorial nas cores do mar, em minúsculo
- Título: Inter Tight 800, 122 px, letras apertadas, Marinho `#17323F`; palavra em itálico Fraunces 600, 128 px, Azul Fundo `#2F5D74`. Nota à mão: Caveat 700, 76 px, Marinho na parede clara ou Creme com sombra no escuro. **Tudo em minúsculo** (o CSS já faz).
- Título logo abaixo da área segura (a partir de 262 px), sobre parede clara e lisa. Seta em onda (`seta_onda`) da nota até a peça.
- HTML: `<h2 class="b-titulo" style="top:262px">você pediu<br><em>uma peça.</em></h2>` e `<div class="b-nota escura" style="left:56px;top:470px">a etiqueta<br>da solara</div>`.
- Entrada: título sobe devagar, a seta se desenha, a nota aparece depois.

### 6.2 Rabisco à mão em azul do mar
- Caveat 700, 96 px, Azul Fundo `#2F5D74` no claro; Creme com sombra no escuro.
- Traços de 7 a 8 px que se desenham como caneta: sublinhado em onda, círculo em volta da etiqueta ou da palavra, risco por cima, brilhos de luz (`sublinhado_onda`, `rabisco_circulo`, `risco_mao`, `brilhos`, cor `#2F5D74` ou `#FCFDF5` com sombra).
- HTML: `<p class="f-mao" style="top:262px">tudo isso por uma peça só?</p>`. Frase entra letra por letra ou palavra por palavra.

### 7.1, 7.4 e 7.6 Adesivos de verão
- Libre Caslon Condensed 500, 116 px, minúscula. Creme com sombra suave sobre tecido, peça ou céu; Cacau `#3A1F0E` (`.escura`) na parede clara.
- 2 a 4 emojis do iPhone em volta (hibisco, concha, onda, coração branco, sol, laço, brilho), 55 a 95 px, um pouco tortos, **sem encostar nas letras**.
- 7.1 reto: `<p class="g-frase" style="top:1010px">tudo isso por<br>uma peça só?</p>`.
- 7.4 arco para cima: `frase_curva([(linha1, arco(540, 420, 760, 58)), (linha2, arco(540, 536, 700, 58))])`. Base da 1ª linha em 400 px ou mais.
- 7.6 onda leve: `frase_curva([(linha1, onda(540, 400, 800, 34)), (linha2, onda(540, 516, 740, 34))])`.
- Entrada: a frase entra inteira, subindo de leve; os adesivos aparecem um a um, com um pulinho pequeno.

### 8.3 Serifa pequena em cima, palavra grande à mão
- Serifa: DM Serif Display, 84 px, Terracota `#B4532A` no claro, Sol `#F2C14E` com sombra no escuro. Mão: Dancing Script 700, 150 px, Cacau no claro, Creme com sombra no escuro.
- HTML: `<div class="h-bloco" style="top:262px"><span class="h-serif">você pediu</span><span class="h-mao">uma peça.</span></div>` (no escuro, `h-bloco claro`). 1 emoji do tema ao lado.
- Entrada: a serifa aparece, depois a palavra à mão se escreve da esquerda para a direita (máscara que abre).

### 13.1 Faixas de maré azuis
- Courier Prime Bold, 74 px, uma palavra por faixa Azul Solara `#64A6C9`, letra Marinho, desalinhadas como ondas (`faixas()`); 2 ou 3 brilhos de luz no fim.
- Nunca faixa creme ou branca. É a única com cor atrás das palavras, por escolha dela.
- Entrada: uma faixa por vez, entrando de lado como onda.

## 3. Rodízio
1. Antes das opções de um Reels novo, olhar "Onde cada estilo já foi usado" (abaixo).
2. Oferecer **3 opções** de visual: duas do cardápio que **não** apareceram nos últimos 3 Reels e **uma ideia nova** inventada para aquele vídeo, sempre dentro do acabamento fixo.
3. Combinar o estilo com o vídeo (coluna "Combina com").
4. Ideia nova aprovada e entregue: entra no cardápio com o próximo número (14, 15...). Recusada: anotar o porquê em "Gosto da Stephanie".
5. Registrar aqui cada Reels entregue.

### Onde cada estilo já foi usado
| Data | Reels | Estilo | Situação |
|---|---|---|---|
| 2026-11-30 | Teste 1, "Como chega pra você" (`criativos/2026-11-30-reels-como-chega/`) | 7.4 | refação em prévia |
| 2026-11-30 | Teste 2, "Regras da madame" (`criativos/2026-11-30-reels-detalhes/`) | 8.3 | refação em prévia |
| 2026-11-30 | Teste 3, "Presente de Natal" (`criativos/2026-11-30-reels-presente/`) | 6.2 | refação em prévia |

## 4. Fontes (gratuitas, uso comercial liberado)
Em `modelo/assets/fontes/`, com a licença de cada uma: Inter Tight, Fraunces itálico, Caveat, Libre Caslon Condensed, Dancing Script, DM Serif Display, Courier Prime Bold e Instrument Sans (SIL Open Font License). Italiana e Work Sans continuam para as outras peças e para o logo.

Cores só dos Reels: Cacau `#3A1F0E`, Terracota `#B4532A`, Sol `#F2C14E`. As outras são da paleta da marca.
