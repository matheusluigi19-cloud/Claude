---
name: legenda-solara
description: Legendas, textos de post e de story, bio, respostas de DM e hashtags da Madame Solara, no tom da marca e sem cara de texto de IA. Use quando a Stephanie pedir legenda, texto para post ou story, hashtags, bio do Instagram, mensagem para cliente, ou "revisa esse texto". As outras skills *-solara chamam esta para os textos.
---

# Legenda e textos da Madame Solara

## Antes de escrever
1. Leia `.agents/product-marketing.md` (voz, palavras a usar e a evitar) e as "Regras da marca que valem para tudo" do `CLAUDE.md`.
2. Saiba o que o post mostra (peça, loja, dica) e qual é a ação esperada (chamar na DM, visitar a loja, salvar o post). Se faltar dado real (nome da peça, cor, tamanho, preço), pergunte.

## A voz
Acolhedora, cuidadosa, calma e confiante. Fala de você para você, como quem atende na loja. Meio-termo entre amiga e elegante.
- Pode abrir com "Oi, madames!" ou "Madames,", mas não em toda legenda.
- Assinatura "Você é o seu padrão!" quando o post fala de autoestima, de escolher a peça, ou no fim de um carrossel. Não em todo post.
- Palavras da casa: peça, resort, dias de sol, escolhida com carinho, com calma, provar, achar o seu tamanho, Salvador.

## Formato da legenda
1. **Primeira linha** (aparece antes do "mais"): o assunto, concreto, em até 12 palavras.
2. **Corpo:** 1 a 3 frases curtas sobre o que está na imagem (detalhe verdadeiro da peça, como usar, como cuidar).
3. **Chamada:** uma ação calma e clara. "Para comprar, chame na DM." "Venha provar na loja, em Cajazeiras." "Salve para consultar depois."
4. **Endereço/horário** só quando o post é sobre a loja ou quando a chamada é visitar.
5. **Hashtags:** de 3 a 5, no fim, misturando assunto e lugar. Banco: `#modapraia #modapraiasalvador #biquini #maio #modaresort #saidadepraia #salvador #cajazeiras #lojasalvador`. Escolha as que combinam com o post.

Tamanho: de 30 a 90 palavras na maioria dos posts. Emoji: de 0 a 3, no fim de frase, nunca no lugar de palavra (🌞 🌊 🐚 ☀️ combinam com a marca).

## Proibido (marca)
Passe o `ferramentas/checklist-marca.md`, parte "Texto". Os mais comuns: "autoral"/"exclusiva", urgência ("corre", "últimas unidades", "só hoje"), prometer troca, inventar preço ou frete, travessão (—), telefone.

## Proibido (cara de texto de IA)
Releia e corte:
- **"Não é só X, é Y."** / "Mais do que um biquíni, ..." → diga direto o que a peça é.
- **Abertura genérica:** "Quando o assunto é...", "Imagine...", "Você já parou para pensar...", "No mundo de hoje...", "Se você é do tipo que..."
- **Pergunta seguida da resposta:** "O segredo? Medir antes." → "Antes de escolher, vale medir."
- **Trios automáticos:** "leve, elegante e confortável" em toda frase. No máximo um trio por legenda, e só se os três forem verdade.
- **Frase de efeito vazia no fim:** "Porque você merece.", "E isso muda tudo.", "Simples assim."
- **Palavras de propaganda:** "perfeito", "incrível", "imperdível", "que vai transformar", "elevar o seu estilo", "o look dos sonhos", "arrasar", "diva" (a marca é calma).
- **Enchimento:** "Vale ressaltar que", "Além disso", "É importante lembrar".
- **Ritmo de robô:** todas as frases do mesmo tamanho. Misture uma curta com uma mais longa.
- **Exagero de emoji** ou emoji em toda linha.

## Entrega
- Mostre a legenda pronta para copiar (bloco de texto), e embaixo, se fizer sentido, **uma variação** com outro começo.
- Quando a legenda for de uma peça em `criativos/<peça>/`, salve também em `legenda.txt` nessa pasta.
- Revisão de texto da Stephanie: devolva o texto corrigido e, em até 3 tópicos curtos, o que mudou e por quê. Respeite o jeito dela de escrever; mude só o que quebra as regras ou atrapalha a leitura.

## Outros textos
- **Story com texto:** até 12 palavras na arte. Enquete: pergunta curta + duas opções de até 3 palavras.
- **Bio:** até 150 caracteres. Base: "Moda praia & resort em Salvador · Você é o seu padrão! · Loja em Cajazeiras, todos os dias · Compre pela DM".
- **Resposta de DM:** cordial, curta, com o próximo passo (tamanho, foto da peça no corpo, endereço). Lembre que não há troca: ajude com o tamanho antes da compra.
- **Texto alternativo** (acessibilidade): quando o post for de peça, ofereça junto uma descrição curta da imagem para o campo "Texto alternativo" do Instagram (configurações avançadas). Até 125 caracteres, dizendo o que se vê: "Biquíni azul-claro de lacinho, em fundo creme".

## Desculpa × Realidade
| Desculpa para pular uma regra | Realidade |
|---|---|
| "Uma frase de efeito no fim deixa mais bonito." | Frase de efeito vazia é a marca registrada de texto de IA. Termine na chamada. |
| "Ela não disse o tecido, escrevo 'tecido leve'." | Detalhe não confirmado é invenção. Descreva só o que se vê na foto ou pergunte. |
| "Mais hashtags, mais alcance." | De 3 a 5. Muitas hashtags parecem desespero e não ajudam. |
| "'Troca fácil' tranquiliza a cliente." | Não há troca. Prometer o que a loja não faz vira problema com cliente. |
| "Na revisão dela, aproveito e reescrevo tudo no meu estilo." | Mude só o que quebra regra ou atrapalha a leitura. O texto é dela. |

## Sinais de alerta
- Primeira linha genérica, que serviria para qualquer loja.
- Todas as frases do mesmo tamanho.
- "Perfeito", "incrível", "arrasar" ou qualquer palavra da lista de propaganda.
- Travessão (—) em qualquer lugar.
- Endereço ou horário diferente do `.agents/product-marketing.md`.

## Conferência final (só marque com a prova na mão)
- [ ] Reli o texto procurando cada item de "Proibido (cara de texto de IA)".
- [ ] Passei a parte "Texto" do `ferramentas/checklist-marca.md`.
- [ ] Cada fato da legenda (cor, peça, endereço, horário) veio da Stephanie, da foto ou do `.agents/product-marketing.md`.
- [ ] Entre 3 e 5 hashtags e no máximo 3 emojis.
- [ ] Se é de uma peça em `criativos/`, `legenda.txt` está salva lá.
