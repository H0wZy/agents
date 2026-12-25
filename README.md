# agents

Meu time de agentes de IA, com nomes em latim. Cada um tem um trabalho, um modelo e um nível de esforço definidos no próprio arquivo.

## Organização

Cada IA tem a sua pasta, no caminho oficial dela.

| IA | Pasta | Situação |
|---|---|---|
| Claude Code | [`.claude/agents`](.claude/agents) e [`.claude/skills`](.claude/skills) | pronto |
| Codex | `.codex/agents` | a fazer |
| Antigravity | a definir pela documentação oficial | a fazer |

## O time

| Agente | Trabalho | Modelo | Esforço |
|---|---|---|---|
| [`ira-domini`](.claude/agents/ira-domini.md) | "A ira do Senhor", o mais forte: o problema que ninguém resolveu, a decisão difícil de desfazer. Fala português misturado com latim | Opus 5.6 | max |
| [`artifex`](.claude/agents/artifex.md) | Programação do dia a dia | Sonnet | high |
| [`vulcanus`](.claude/agents/vulcanus.md) | Bug difícil, desempenho, trabalho arriscado | Sonnet | max |
| [`velox`](.claude/agents/velox.md) | Tarefa repetitiva com receita pronta | Sonnet 5.5 | low |
| [`argus`](.claude/agents/argus.md) | Pesquisa na web, sempre com fonte | Haiku | high |
| [`pygmalion`](.claude/agents/pygmalion.md) | Modelagem 3D no Blender | Opus 5.6 | high |

### Do jogo Lei do Corre (Unreal Engine)

Citam caminhos do repositório do jogo, que é privado. Servem de modelo para um time de jogo.

| Agente | Trabalho | Modelo | Esforço |
|---|---|---|---|
| [`daedalus`](.claude/agents/daedalus.md) | Level design: mapa, rotas, kit modular | Opus 5.6 | high |
| [`faber`](.claude/agents/faber.md) | C++ e scripts da Unreal | Sonnet 5.5 | medium |
| [`corvus`](.claude/agents/corvus.md) | Cruza docs, specs, logs e código | Haiku | medium |
| [`lynx`](.claude/agents/lynx.md) | Busca rápida | Haiku | low |

## O conselho: `/concilium`

Cinco agentes julgam uma decisão. Cada um vota sozinho, depois todos leem as opiniões sem nome e votam de novo. A sessão principal preside, confere os fatos e entrega o veredito. Quem decide é a pessoa.

| Senador | Ângulo |
|---|---|
| [`numa`](.claude/agents/numa.md) | As regras: o que já foi decidido, público, dinheiro |
| [`cato`](.claude/agents/cato.md) | A oposição: faz de tudo para derrubar |
| [`agrippa`](.claude/agents/agrippa.md) | A execução: trabalho real, o que quebra, primeiro passo |
| [`janus`](.claude/agents/janus.md) | As alternativas, e se dá para voltar atrás |
| [`peregrinus`](.claude/agents/peregrinus.md) | O de fora: julga sem contexto nenhum, numa pasta vazia |

O método vem do [llm-council](https://github.com/karpathy/llm-council), de Andrej Karpathy. O papel de quem é de fora vem da [versão em skill](https://github.com/aiwithremy/claude-skills-llm-council) de Ole Lehmann. O texto daqui é próprio.

## Instalar no Claude Code

Copie os arquivos para a sua pasta pessoal e abra uma sessão nova:

```bash
git clone https://github.com/H0wZy/agents.git
mkdir -p ~/.claude/agents ~/.claude/skills
cp agents/.claude/agents/*.md ~/.claude/agents/
cp -r agents/.claude/skills/concilium ~/.claude/skills/
```

O `concilium` usa Python 3 e o comando `claude` no terminal. Para falar direto com o mais forte: `claude --agent ira-domini`.

Os outros agentes respondem à sessão principal em chinês clássico (文言) para gastar menos tokens; apague essa linha do arquivo se preferir outro idioma.

`python scripts/sync.py` (ou o duplo clique em `sync.bat`) faz essa instalação sozinho: instala o que falta e lista o que está diferente, sem sobrescrever. Com `--push`, o repositório vale sobre a máquina; com `--pull`, as mudanças da máquina vêm para o repositório. Os agentes do jogo só são instalados se existir `~/projects/LeiDoCorreUE`.
