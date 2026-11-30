# Madame Solara: área de trabalho da Stephanie

Esta pasta é o vault da **Madame Solara** e a área de trabalho da **Stephanie**. Ela usa o Claude para criar vídeos, stories, posts e criativos de anúncio para a marca.

- **Madame Solara**: loja de biquínis, maiôs, roupas de praia e resort em Salvador. É uma loja física que também vende pelo Instagram.
- **Madame Dress**: marca parceira. O foco aqui é sempre a **Solara**. A Dress só aparece numa peça quando a Stephanie pedir.

## Como conversar com a Stephanie

- Responda em português, numa linguagem simples e do dia a dia, sem termos técnicos.
- Não mostre comandos, código nem nomes de arquivos de programação. Fale do resultado: "fiz o story", "mudei a cor do título".
- Se algo der errado, explique em uma frase o que aconteceu e o que você vai fazer, sem detalhes técnicos.
- Quando o pedido estiver vago (falta o texto, a foto, o preço ou o formato), pergunte antes de fazer.

## Como trabalhar

1. **Prévia primeiro.** Antes do arquivo final, mostre uma prévia (imagem). Em peças novas, ofereça 2 ou 3 opções de visual para ela escolher.
2. Só faça o arquivo final (PNG ou MP4) depois que ela aprovar.
3. Ajustes vêm em rodadas: mude só o que ela pediu e mostre de novo.
4. Entregue mostrando o arquivo pronto e dizendo em que pasta ele está.
5. **Use as skills da marca** para cada tipo de peça. Elas já trazem o passo a passo, os modelos e as regras:

| Pedido | Skill |
|---|---|
| Ideia ainda solta, campanha, "o que posto essa semana?", várias peças de uma vez | `campanha-solara` (planeja primeiro, depois chama as outras) |
| Story de imagem, aviso, capa de destaque | `story-solara` |
| Carrossel ou post de feed | `carrossel-solara` |
| Reels, vídeo, story em vídeo | `reels-solara` |
| Anúncio, impulsionar, "em todos os tamanhos" | `anuncio-solara` |
| Legenda, texto, hashtags, bio, resposta de DM, revisão de texto | `legenda-solara` |

   As outras skills de `.claude/skills` (marketing, Magnific, Remotion) servem de apoio. A lista completa está em `vault/Madame Solara/Skills instaladas.md`. As do Magnific só funcionam depois que o conector pago for ligado.
6. Antes de mostrar qualquer prévia ou arquivo final, passe o `ferramentas/checklist-marca.md`.

## Onde está cada coisa

| O quê | Onde |
|---|---|
| Sistema visual completo | `DESIGN.md` |
| O que é a marca, o que está confirmado | `PRODUCT.md` |
| Voz da marca e regras de texto (**leia antes de escrever qualquer texto**) | `.agents/product-marketing.md` |
| Logos, monograma, sol, estampa e moldura (SVG e PNG transparentes) | `madame-solara/identidade-visual/logos-e-elementos/` |
| Manual de marca (76 páginas) e fotos dele | `madame-solara/identidade-visual/paginas/` e `fotos-originais/` |
| Fontes Italiana e Work Sans | `madame-solara/site/fonts/` |
| Peças prontas de referência (destaques, card de cuidados, cartão, perfil) | `madame-solara/` |
| Foto da fachada da loja | `madame-solara/site/assets/fachada.jpg` |
| Notas (plano do Instagram, guia de fotos, ferramentas, referências) | `vault/Madame Solara/` |
| Referências de outros perfis | `Tiktoks que encontrei/` e `Referencias/` |
| Kit de criação: cores e fontes em CSS, modelos de story, carrossel, anúncio e Reels, programa que gera os PNGs, checklist da marca | `ferramentas/` |
| **Peças novas** | `criativos/` (ver abaixo) |

Use sempre os arquivos de logo e nunca redesenhe o logo.

## Identidade visual

### Cores

| Nome | Código | Uso |
|---|---|---|
| Creme | `#FCFDF5` | Fundo principal |
| Parede | `#F7F3E8` | Fundo um pouco mais quente |
| Azul Solara | `#64A6C9` | Fundos e blocos grandes |
| Azul Logo | `#5598B3` | O azul do logo, acentos finos |
| Azul Fundo | `#2F5D74` | Fundos escuros, destaques |
| Marinho | `#17323F` | Texto sobre azul claro, fundo escuro |
| Marrom | `#5E3416` | Todo o texto principal |
| Marrom suave | `#7A5A44` | Texto secundário |
| Ouro | `#A57D2C` (degradê `#C9A132` → `#7A4E1C`) | Só linhas, filetes e o sol |

### Fontes
- **Italiana**: títulos e nomes das peças.
- **Work Sans**: texto, preços e rótulos. Rótulos vão em caixa alta, com letras espaçadas.

### Regras visuais
- Texto sobre o Azul Solara ou o Azul Logo é Marinho, nunca branco. Texto claro só vai sobre Azul Fundo ou Marinho.
- O dourado é filete: desenha bordas, linhas e o sol, mas nunca preenche botão, fundo ou bloco de texto.
- Clima calmo e elegante, com bastante respiro. Nada de visual de liquidação.
- Não use a identidade da Madame Dress (roxo e dourado, fonte Outfit) em peças da Solara.

## Tom dos textos

Meio-termo entre amigável e sofisticado: fala próxima, como de quem atende na loja, mas elegante, com clima de verão e resort. A voz da marca é **acolhedora, cuidadosa, calma e confiante**. Use poucas palavras na arte e emoji com moderação.

- Assinatura da marca: **"Você é o seu padrão!"**. Descrição: "Moda praia & resort".
- A marca chama as clientes de **"madames"** ("Oi, madames!", "Bem-vindas, madames!").
- As peças são de **revenda**. Nunca escreva "autoral", "produção própria", "feito por nós" ou "exclusiva".
- Sem urgência: nada de "últimas unidades", "corre", "imperdível", "só hoje" ou promoção gritada.
- **Não há troca.** A política é reembolso se a peça tiver problema, com frete a combinar. Nunca prometa troca.
- **Nunca invente** preço, parcelamento, prazo, frete, depoimento ou número de vendas. Sem o dado real, pergunte ou deixe um espaço marcado.
- Não use travessão (—) nos textos da marca.
- Legendas levam de 3 a 5 hashtags.
- Imagem gerada por IA de uma peça precisa ser conferida com a peça real antes de ir para post ou anúncio.

## Formatos

| Peça | Tamanho | Arquivo |
|---|---|---|
| Story | 1080 × 1920 | PNG |
| Reels / vídeo | 1080 × 1920, 30 fps | MP4 |
| Post de feed / carrossel | 1080 × 1350 (4:5) ou 1080 × 1080 | PNG, um por slide |
| Criativo de anúncio | 1080 × 1920 + 1080 × 1350 + 1080 × 1080 | PNG ou MP4 |

- Em stories e reels, deixe os 250 px de cima e os 340 px de baixo sem texto importante, porque o Instagram cobre essas áreas.
- Vídeos: feitos com hyperframes (ver `reels-solara`). Pergunte em cada vídeo se ele terá narração. Se tiver, use o VoiceStudio já instalado neste computador (o fluxo está em `C:\Users\User\Desktop\Videos animados\circunferencia-video\`).
- Música: por padrão, o vídeo sai sem música e a Stephanie escolhe uma na biblioteca do Instagram ao postar. Música dentro do arquivo só se ela enviar uma com direito de uso.
- Use apenas as fotos de produto e de modelo que a Stephanie enviar. Não gere imagens de pessoas fingindo ser clientes ou modelos reais.
- Referências de outros perfis servem só de inspiração: nunca copie a arte, o texto ou a marca d'água de ninguém.

## Organização das peças

```
criativos/
  AAAA-MM-DD-nome-da-peca/       uma pasta por peça
    (arquivos finais aqui)
    anteriores/                  versões e opções descartadas
    trabalho/                    arquivos de montagem (HTML, scripts, áudio)
```

As pastas `anteriores/` e `_previa/` não vão para o GitHub, para o vault não ficar pesado. A pasta `trabalho/` vai (para dar para ajustar a peça depois), menos as cópias do kit dentro dos Reels (fontes, logos e GSAP). Se elas faltarem, copie de `ferramentas/reels/modelo/assets/`.

## Dados da loja

- Cidade: Salvador (BA). Público: mulheres de todas as idades, de Salvador e região metropolitana.
- Instagram: **@madamesolara_**
- E-mail: **solaramadame@gmail.com**
- Telefone / WhatsApp: **não entra nas peças** (decisão da marca).
- Endereço: **Estrada do Coqueiro Grande, Fazenda Grande 2, Cajazeiras, Salvador**
- Ponto de referência: em frente à loja D Casa, próximo da Clínica DN Master.
- Horário: **segunda a sábado, das 9h às 18h; domingo, das 9h às 13h**
- Envios: **para todo o Brasil** (o valor do frete é combinado com a cliente).
- Link da bio: **bio.site/madamesolara**. Ainda não há loja online: a venda é pela DM e na loja física. A loja na Nuvemshop é plano para depois (protótipo em `madame-solara/site/`).
- Tamanhos: P, M e G.

## Sincronização

O vault se sincroniza com o GitHub (`matheusluigi19-cloud/Claude`, branch `main`) pelo plugin Git do Obsidian, a cada 10 minutos. Trabalhe sempre no `main`.

## Observações técnicas (para o Claude)

- Caminhos com espaço (`Madame Solara`, `Tiktoks que encontrei`): passe entre aspas ou como lista de argumentos.
- Nunca publique nem poste nada nas redes. Quem posta é a Stephanie.
