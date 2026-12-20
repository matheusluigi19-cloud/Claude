---
tipo: referencia
data: 2026-12-20
tags: [aprendizado, claude-code, tokens, custo]
---

# Workshop da Anthropic: como o Claude Code gasta tokens (2026-12-20)

Vídeo de 27 minutos postado no X por @ronixtec ([link](https://x.com/ronixtec/status/2134270294801920454)). É a gravação de um webinar oficial da Anthropic chamado "Maximizing value from Claude Code", apresentado por uma pessoa do time da Anthropic.

**Atenção:** a legenda do post promete "mais de 100 agentes em loop, agente chefe, agentes PM, enxame que aprende sozinho". O vídeo não fala nada disso. O assunto é só economia de tokens numa sessão comum e as configurações para equipes.

## A ideia central
Cada pedido não vai sozinho: vai junto com as instruções do sistema, as ferramentas, o CLAUDE.md, os nomes e descrições das skills e dos conectores, e toda a conversa até ali. Um pedido vira várias idas e voltas (ler arquivo, editar, rodar teste), e em cada uma a conversa inteira é mandada de novo. O que salva é o cache: a parte do começo que não mudou sai bem mais barata (cerca de um décimo do preço). A meta não é usar menos o Claude, e sim fazer os tokens irem para o que foi pedido.

Três tipos de token: entrada (o que vai), saída (o que volta, incluindo raciocínio e chamadas de ferramenta, o mais caro) e entrada em cache (a mais barata). Tabela mostrada no vídeo, em dólar por milhão de tokens (entrada / cache / saída): Haiku 4.5 1 / 0,10 / 5; Sonnet 5 2 / 0,20 / 10; Opus 5 5 / 0,50 / 25; Fable 5.1 10 / 0,25 / 50.

## O que ela ensina a fazer
1. **Modelo certo para a tarefa.** O modelo multiplica todo o resto. Haiku para coisa rápida e bem descrita, Sonnet para o dia a dia, Opus para bug difícil ou terreno desconhecido, Fable para o problema que ninguém viu.
2. **Dar o contexto certo.** Citar o arquivo com @ no pedido economiza uma ida e volta. Usar /context numa sessão nova para ver o que está pesando.
3. **CLAUDE.md enxuto.** Só o que serve para toda tarefa. Passo a passo de tarefa específica vai para skill, que só carrega quando precisa. Rodar a skill `/claude-api prompt-audit` para cortar instruções que os modelos novos já não precisam.
4. **Desligar conectores (MCP) que não está usando** na sessão; quando der, usar a ferramenta de linha de comando no lugar.
5. **Saída de comando curta.** Teste que imprime 400 linhas fica na conversa para sempre. Deixar no CLAUDE.md os comandos do dia a dia já no modo silencioso.
6. **Esforço (/effort).** O padrão costuma bastar. Esforço alto gera mais tokens. Regra: se errou por não saber, troque o modelo; se errou por preguiça (pulou arquivo, não rodou teste), suba o esforço.
7. **Limpar entre tarefas.** /clear ao começar algo novo; /compact resume a conversa (dá para dizer o que guardar); /rewind volta alguns turnos. Sessão longa sem limpar gastou o dobro no exemplo dela.
8. **Não quebrar o cache.** Trocar de modelo ou de esforço no meio da sessão faz reler tudo a preço cheio (o Fable 5.1 é exceção no esforço). Escolher modelo, esforço e conectores no começo. Se for trocar no meio, /compact antes.
9. **O cache vence.** Cerca de 1 hora nos planos (Pro, Max, Team), 5 minutos na API e nos subagentes. Fazer /compact antes de sair para almoço ou reunião, não na volta. Retomar sessão do dia anterior relê tudo a preço cheio.
10. **Subagente para pesquisa barulhenta** (log grande, muitos arquivos): ele lê tudo no canto dele e só devolve a conclusão. Não é de graça, mas deixa a conversa principal leve. Dá para usar modelo menor e esforço menor nele.

## Para quem configura a equipe
Configurações gerenciadas no painel de administração: modelo inicial e quais podem ser usados, esforço inicial (e teto no Enterprise), tempo do cache, conectores permitidos, CLAUDE.md da organização. OpenTelemetry mostra por pessoa a parte lida do cache, a evolução de tokens por sessão e o custo por modelo. Limites de gasto por organização, grupo ou pessoa.

## Os três pontos finais do vídeo
1. Decidir no começo e não mexer (modelo, esforço, conectores).
2. Escolher bem o que entra na conversa (@ nos arquivos, CLAUDE.md enxuto, passos em skills, trabalho barulhento em subagente).
3. Não deixar uma sessão rodar para sempre (/clear em tarefa nova, /compact antes de sair).
