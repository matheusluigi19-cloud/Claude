---
tipo: referencia
data: 2026-11-30
tags: [criativos, referencias, carrossel, anuncios]
---

# Referências de criativos (TikTok)

As imagens estão na pasta `Tiktoks que encontrei/`, na raiz do vault. São 22 slides de carrosséis do TikTok sobre usar o Claude para criar conteúdo, de três perfis. Servem só de inspiração: não copiar a arte, o texto nem a marca d'água de ninguém.

## O que vem de cada perfil

| Imagens | Perfil | Assunto |
|---|---|---|
| 1 a 6 (18.19.45 a 18.20.12) | @socialmediadeelite | Projeto no Claude que gera carrosséis a partir de uma instrução fixa e de referências |
| 7 a 12 e 17 (18.20.20 a 18.20.21) | Mobile Editing Club | Claude para marcas: tradução, um conteúdo em vários formatos, variações de anúncio, fotos de produto em lote, Figma |
| 13 a 16 e 18 a 22 (18.20.21 (3) em diante) | AdPanel | Ferramenta paga que gera fotos de produto a partir de uma referência |

## O que aproveitar na Madame Solara

### 1. Gerador de carrosséis com estrutura fixa
A ideia: uma instrução fixa e uma pasta de carrosséis de referência, para o Claude montar o carrossel inteiro a partir de um tema.

Estrutura adaptada à Solara, sem o tom de urgência dos perfis de "viral":
1. **Capa:** uma frase só, que faz parar de rolar (por exemplo, "O biquíni certo começa pela medida").
2. **O ponto:** a dúvida ou o desejo da cliente (tamanho, combinar o look, cuidar da peça).
3. **Slides 3 a 5:** a resposta, com a peça no centro, um assunto por slide.
4. **Último slide:** chamada calma ("Chame na DM", "Venha provar na loja") e a assinatura "Você é o seu padrão!".

Próximo passo: virar uma skill própria (`carrossel-solara`) que já leia o contexto da marca.

### 2. Uma peça em todos os formatos
Cada criativo aprovado sai em 9:16 (story e Reels), 4:5 (feed) e 1:1, adaptando o layout em vez de só cortar. Já está como regra no `CLAUDE.md`, na tabela de formatos.

### 3. Variações de anúncio
Para anúncio, gerar de 3 a 5 variações de título e texto da mesma peça, para testar qual traz mais DM. A skill `ad-creative` já faz isso.

### 4. Visual dos carrosséis do Mobile Editing Club
Fundo creme, título grande com serifa e uma palavra em itálico, um acento terroso. É bem próximo da paleta da Solara (creme, marrom, Italiana) e serve de referência de estilo para carrossel de dica.

### 5. "Deixe o Claude dirigir a foto"
Para foto de produto com IA, uma frase simples funciona melhor que um prompt enorme. Diga a peça e as cenas ("na areia com luz de fim de tarde", "pendurada na arara da loja", "dobrada com o cartão de agradecimento") e deixe a luz e o ângulo com o Claude. Só vale quando houver fotos reais das peças e um gerador ligado (Magnific). A imagem gerada sempre é conferida com a peça real.

## O que não serve

- **AdPanel:** outra assinatura paga que faz o mesmo que o Magnific. Escolher um só.
- **Tradução para outras línguas:** o público é de Salvador.
- **Figma:** a marca não usa.
- **"Comenta tal palavra que eu te mando":** isca de comentário, foge do tom calmo da marca.

Ver também: [[Ferramentas para criativos]], [[Skills instaladas]], [[Plano de lançamento do Instagram]].
