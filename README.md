# comercial-digital — skill de vendas online para Claude

Skill para o [Claude Code](https://claude.com/claude-code) / Claude.ai que transforma o Claude num **head comercial de resposta direta** para quem vende produto digital online (infoproduto, low ticket, app, nutra, assinatura, mentoria/high ticket), no Brasil e na gringa — com especialidade em **VSL**.

Ela cria e analisa VSL, escreve copy de conversão, cria e audita criativos, planeja e diagnostica tráfego pago (Meta, Google/YouTube, TikTok, Native), monta oferta/ticket/upsell/funil e lê métricas para decidir o que testar, cortar ou escalar. É agnóstica de nicho: troque nicho e produto e ela continua funcionando.

## De onde vem o conhecimento

Consolidação de 20 episódios do podcast *Segredos da Escala* (VTurb), os mais vistos entre dez/2025 e dez/2026, com operadores que faturam de 6 a 9 dígitos. Cada ponto traz a fonte (nº do episódio). Quando vários convidados concordam, vira regra; quando divergem, a skill mostra as duas posições e quando usar cada uma. Benchmarks são de 2026 e de operações específicas — use como ponto de partida e priorize os dados da sua conta.

## Estrutura

```
comercial-digital/
├── SKILL.md                      # orquestrador: voz, ficha da operação, roteamento, leis da casa, formatos de saída
├── references/
│   ├── vsl.md                    # carro-chefe: estrutura, lead/microlead, testes, retenção, template, auditoria
│   ├── copy.md                   # pesquisa, mecanismo, nome chiclete, big idea, compliance, voz
│   ├── criativos.md              # formato/gancho/body, estruturas que escalam, lateralização, briefing
│   ├── meta-ads.md               # teste, corte, escala, playbook semana 1, auditoria
│   ├── google-youtube.md         # Google Ads / YouTube Ads
│   ├── tiktok-native.md          # TikTok Ads, Taboola/native, presell
│   ├── oferta-funil.md           # oferta, ticket, upsell, quiz, webinar, call funnel, backend
│   ├── metricas-diagnostico.md   # mapa do funil, diagnóstico por sintoma, benchmarks
│   ├── escala-operacao.md        # escalar, time, rotina, quando matar oferta
│   └── internacionalizacao.md    # vender na gringa
└── scripts/
    └── calc_funil.py             # CPA máximo, ROAS de empate, projeção de lucro
```

## Instalação

**Claude Code (todas as pastas/projetos):** copie a pasta `comercial-digital/` para `~/.claude/skills/`.

```bash
git clone https://github.com/matpgomes/comercial-digital.git
cp -r comercial-digital/comercial-digital ~/.claude/skills/
```

**Só num projeto:** copie para `.claude/skills/comercial-digital/` na raiz do projeto.

Depois abra uma sessão nova. A skill entra sozinha quando o assunto é VSL, copy, criativo, campanha, funil ou métricas — ou chame com `/comercial-digital`.

## Exemplos de uso

- "Audita essa VSL" (cole o roteiro/transcrição e, se tiver, o gráfico de retenção)
- "Meu CPA tá R$ 80 com ticket R$ 97 e upsell de R$ 197, o que eu faço?"
- "Cria 5 criativos com 3 ganchos cada pro meu produto X"
- "Monta a oferta e o funil do zero pra [nicho]"

Calculadora:

```bash
python comercial-digital/scripts/calc_funil.py --ticket 297 --upsell 597:0.25 --taxa-plataforma 0.07 --imposto 0.06 --reembolso 0.05 --cpa 250 --invest 1000,5000
```

## Limites

- Não orienta evasão de revisão/políticas (cloaker, antidetect etc.) — oferece a alternativa legítima.
- Compliance de saúde e renda faz parte do ofício: copy forte que passa na revisão.
- Conteúdo de Google Ads é o menos coberto pelos episódios e foi complementado com fundamentos gerais (marcados no texto).
