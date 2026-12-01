# Métricas e diagnóstico de funil

O cérebro analítico da skill. Use para: ler números que o usuário trouxer, achar o gargalo, decidir o que testar, calcular quanto dá para pagar por cliente e julgar se um teste já pode ser decidido. Fonte: 20 episódios do "Segredos da Escala" (VTurb, 2026). Tags (#nnn) = episódio. Detalhes de criativo (hook, formato, CTA) estão em `criativos.md`.

**Calculadora:** existe `scripts/calc_funil.py`, que calcula receita líquida por comprador, CPA de break-even, CPA máximo para uma margem-alvo, ROAS de break-even (sobre o faturamento bruto do front, que é o que o gerenciador mostra) e projeções de lucro por nível de investimento, a partir de ticket, bumps, upsells, backend, taxas, imposto, reembolso, custos e câmbio. Rode `python scripts/calc_funil.py --help`. Exemplo: `python scripts/calc_funil.py --ticket 297 --upsell 597:0.25 --upsell 797:0.10 --taxa-plataforma 0.07 --imposto 0.06 --reembolso 0.07 --cpa 250 --invest 5000,20000,50000`. Prefira o script a fazer a conta de cabeça quando houver números reais.

## Sumário
0. Vocabulário (ROI x ROAS no mercado BR)
1. Hierarquia de leitura: o que olhar primeiro
2. Mapa do funil, métrica a métrica
3. Árvore de diagnóstico por sintoma
4. Unit economics: fórmulas e quanto pagar por cliente
5. Regras de decisão de teste
6. Tabela-mestra de benchmarks
7. Erros comuns de leitura
8. Como conduzir uma análise (roteiro para o modo análise)

---

## 0. Vocabulário

- No mercado brasileiro de DR, **"ROI" quase sempre significa faturamento ÷ investimento em mídia** (ou seja, ROAS). "ROI 2" = cada R$ 1 investido voltou R$ 2 de faturamento. Os números dos episódios seguem esse uso. Pergunte ao usuário se o "ROI" dele já desconta taxa, imposto e reembolso, porque isso muda o break-even.
- **ROAS de front**: faturamento só do produto de entrada ÷ mídia. **ROAS do funil**: front + bump + upsells (+ backend no horizonte aceito) ÷ mídia.
- **CPA/CAC**: custo de mídia por comprador do front.
- **IC**: initiate checkout (checkout iniciado). "CPI" em #171 = custo por IC.
- **Play rate** tem dois sentidos: no criativo, reproduções ÷ impressões (stop-scroll, #179); na VSL, plays ÷ visitas da página.
- **Hook rate**: retenção nos 3 primeiros segundos do anúncio. **Hold rate**: retenção até ~75% do anúncio (#171).

---

## 1. Hierarquia de leitura

**Consenso forte: venda/ROAS primeiro, métricas secundárias depois** (#143, #140, #178, #179, #171, #175, #160). A métrica do funil é lucro (#159 Kauê). Secundárias servem para explicar o porquê e para achar furos — nunca para decidir contra a venda.

Exemplos de por que a ordem importa:
- Headline A com 60% de interação e B com 50%: **B converteu mais**. "Erro do iniciante é otimizar métrica secundária" (#159).
- Lead que retinha 21% até o pitch converteu ~60% menos que a lead que retinha 13% (#143 João).
- CPC ruim com ROAS 3 está ótimo (#143). Hook rate alto pode ser público errado (#143).

**Ordens de leitura citadas (consolidadas):**
| Fonte | Ordem |
|---|---|
| Criativo (#143) | venda/ROAS → CPC → hook rate |
| Criativo (#179) | vendas e custo/venda → IC e custo/IC → hook rate → play rate do criativo → retenção do body (50/75%) → conversão do body → CTR |
| Criativo (#171, repescagem) | play rate, hook rate, hold rate, CTR, CPM, custo por IC, CPA — só para criativos que já venderam |
| VSL (#178) | retenção do 1º minuto (lead) → retenção até o pitch (body) → conversão sobre quem chegou ao pitch (oferta); conversão geral é a "métrica-mãe" |
| VSL (#140) | play rate → 1º minuto → retenção no pitch → conversão da VSL |
| Funil (#175) | 4 alavancas: CPC, play rate, conversão da VSL, ticket médio |
| Funil (#140) | tráfego (CPM, CPC, CTR, view de página, connect rate) → criativo (hook, body, conversão) → VSL (lead, conversão por lead) → oferta → upsell |
| Oferta nova no TikTok (#145) | play rate → retenção no pitch → conversão de checkout, 3–4 dias contra a métrica-controle |
| Funil (#170) | mantenha as KPIs em mente; quando uma fica vermelha, ataque só ela; se todas estão verdes, às vezes o melhor é não mexer |

**Regra de síntese — use nesta ordem:**
1. **O funil dá lucro?** ROAS do funil vs ROAS de break-even (seção 4).
2. **Onde está o dinheiro perdido?** Fatie de cima para baixo: CPM → CTR/CPC → connect rate → play rate → 1º minuto → pitch → pós-pitch → checkout → upsell → reembolso. Compare cada etapa com o **histórico da própria operação** (benchmark interno, #171) e só depois com o mercado.
3. **Ataque uma métrica por vez**, a pior (#182 Growth Engines; #170).

**Por que secundárias valem mais na VSL do que no criativo** (#178): o funil se estreita (plays → 1º minuto → pitch → cliques → vendas), então as etapas de cima ganham significância estatística muito antes da venda. Uma lead com 20 cliques/4 vendas vs outra com 6/6 — a de 6/6 parece melhor mas tem amostra ínfima. Já o criativo tem impressões de sobra: julgue pelo ROI.

**Divergência sobre métricas intermediárias.** O host (#171, #179) é cético: já viu anúncio e VSL "ruins" nas métricas que vendiam; nunca fez um criativo que não vendia passar a vender corrigindo intermediárias; "se o ROAS está em 4, pare de otimizar play rate e faça mais criativos". Matheus (#171) e Marconi (#179) usam as métricas para achar o porquê, **mas só em peças que já venderam**. Use assim: intermediárias para otimizar o que vende e para diagnosticar erro óbvio (play rate 30% = erro técnico); nunca como critério para aprovar algo que não vende.

---

## 2. Mapa do funil, métrica a métrica

Benchmarks com contexto; "(1 operador)" = só uma pessoa citou. Números variam por nicho, ticket, duração da VSL e nível de consciência — use como ordem de grandeza, e o histórico do usuário como régua principal.

### 2.1 CPM
- **O que é:** custo por mil impressões. Reflete competição no leilão e quão "nativo"/engajável o anúncio parece.
- **Referências:** CPM subir R$ 20–30 "faz toda a diferença" (#171). Fora do Brasil há mercados com CPM muito menor (#176). Facebook cobra ~12–13% de imposto sobre a mídia no Brasil (#145) — inclua no custo.
- **Se ruim:** formato mais nativo/orgânico; mais anúncios na conta; leva de UGC barato (derrubou o CPM da conta inteira, #171); criativos que geram comentário (erro de português proposital baixou CPM, #171). Teste dias: em alguns nichos domingo é caro (#143).

### 2.2 Hook rate / play rate do criativo
- **Definição:** retenção nos 3 s (nativa no Meta desde ~2026, #179); play rate do criativo = reproduções ÷ impressões.
- **Referências:** hook rate 20–25% ruim, 60% bom (#178); 40–50% bom, 30% ok, <30% ruim (bizop EUA, #182); B-roll orgânico como hook 60–70% (#182); react levou 20% → 30% → 60% e o ROI quase dobrou (#140). Play rate do criativo >80% em todos os nichos (#179, 1 operador, "única métrica com regra").
- **Atenção:** métrica terciária (#143). Anúncios com hook rate baixo já abriram com ROAS 15 (#143).
- **Se ruim:** copy do gancho (ângulo + dor/benefício), gancho visual, formato, transplante de hook de outro anúncio.

### 2.3 Hold rate / retenção do body / conversão do body
- **Definição:** retenção a 75% (hold); conversão do body = vendas ÷ quem viu 75% (#179).
- **Se ruim:** hold → edição/dinâmica (inserts, trocas de take, legenda); conversão do body → estrutura da copy, promessa e prova.

### 2.4 CTR
- **Referências:** criativos campeões a **4,5–5%** com R$ 50k/dia de escala, "não é comum" (renda extra BR, #175); +0,5 p.p. de CTR levou um mentorado de R$ 30k para R$ 50k/dia (#175); campeão 3,6% vs desafiante 1,2% (que não escalou apesar de outras métricas melhores, #171); CTR 3% → 1% = 3× menos gente na página (#171). Estático "pôster Netflix" para webinar: 5–6% (#182). CTR de 17% era de imagem + quiz qualificador; em vídeo, CTR altíssimo é alerta de clickbait (#179).
- **Se ruim:** construção do CTA (#171). Se alto com tudo o mais ruim: gancho clickbait.

### 2.5 CPC
- **Referências:** low ticket BR com CTA "teste gratuito" R$ 0,40–0,50 vs R$ 0,80–0,90 sem (#139); por nicho, de R$ 0,50 (crochê, católico) a R$ 3–4 (nichos sofisticados) (#178); clickbait R$ 0,30 com 1º minuto da VSL em 25% (#178); Taboola US$ 0,03–0,05 (#170); TikTok ED US$ 0,02–0,06, diabetes US$ 0,70–1+ (#145).
- **Leitura:** CPC menor costuma vir com conversão menor — "as coisas se igualam"; não refaça a VSL porque a conversão parece baixa num nicho de CPC baixo (#178). CPC caro = o gancho não gera desejo (#160). Saturação em escala: CPC US$ 0,06 → 0,20–0,30 → 0,50–0,60 (#145).
- **CPC máximo:** calcule a partir da conversão da página, do ticket médio e do CAC aceitável (#140). Fórmula na seção 4.

### 2.6 Connect rate / carregamento de página
- **Definição:** % de cliques que viram visualização de página.
- **Leitura:** carregamento ruim pode matar metade do tráfego e o gestor culpa o criativo (#168). Cheque **antes** de mexer em criativo. Variações de carregamento por dispositivo e por domínio.

### 2.7 Play rate da VSL
- **Referências:** upsell 90% (#178); 98% com quiz gamificado antes da VSL (#182); ~50% no TikTok sem presell (#145). Play rate de 30% = erro de tecnologia/integração (#178 host).
- **Se ruim:** infraestrutura (player, autoplay — teste autoplay, #170), headline/thumbnail da página, congruência com o anúncio, presell/quiz que aquece (sobe play e retenção, mas perde tráfego — só vale com CPC barato, #182, #145). VSL que converte bem e não dá ROI frequentemente tem play rate baixo (#140).

### 2.8 Retenção do 1º minuto (lead)
- **Referências (VSL de front, info BR):** 78% numa VSL escalada; muitas escalam com >65–70%; <60% "complexo"; 40% "já zoou" (só 10–15% chegam ao pitch) (#178). ~60% bom, ~30% ruim (nutra BR, #143). 65–70% → 81% com a "lead do Einstein" (#140). 80–88% com quiz antes (#182). Confeitaria 45% → 75% com demonstração prática (#178). Meta de 60%+ numa VSL de 50 min (#175). Upsell: 90% (#178).
- **Se ruim:** teste leads/microleads (seção 3.8); congruência com o criativo (1º minuto no formato e na promessa do melhor criativo); verificar se o criativo é clickbait.

### 2.9 Retenção no pitch
- **Muito dependente da duração.** Referências: 25% com pitch aos 33–35 min; 33% com pitch aos 20 min (#178); 22–23% aos 38 min (#175); 38% aos 40 min, "muito boa" mas não convertia até achar o criativo certo (#177); VSL de ED com >1 h no TikTok: 5–6% em conta nova, ≤15% escalado; diabetes ~30% (#145); VSLs enterprise mais escaladas do VTurb (~1h10) com ~10% no pitch (#179 host). Upsell: 80%; "50% não é bom para upsell" (#178). Webinar bem feito: ~90% no pitch (#182).
- **Leitura:** retenção não é objetivo, conversão é (#175, #143). VSL mais longa leva menos gente ao pitch, porém mais qualificada, e sustenta ticket maior (197 → 297 quando passou de 15–20 para 35 min, #178).
- **Se ruim com 1º minuto bom:** o problema está no body (mecanismo, história) — ver 3.9.

### 2.10 Conversão pós-pitch e conversão geral da VSL
- **Pós-pitch (sobre quem chegou ao pitch):** 10–14% num ticket de R$ 297; 9 → 14% = +50% de vendas; 5% = oferta ruim (#178). Pitch → opt-in/aplicação 37–40% (bizop EUA com software parceiro, #182).
- **Conversão geral:** 4,8% a R$ 197 (#140); 7,8% de quem inicia a VSL (com software parceiro, #182); ~2% das **views únicas** (não plays), native gringa (#170).
- **Sempre leia junto com o preço:** 4% numa VSL de R$ 189 não é melhor que 4,5% a R$ 297 (#175). Use receita por visita (seção 4).
- **Lógica do diagnóstico em 3 partes (#178):** retenção alta + pós-pitch baixo → mexa só na oferta (5 → 10% dobra a receita); pós-pitch bom + ROI baixo → o problema é retenção (pouca gente chega), mexa na lead e no body; 1º minuto ruim → teste leads. Analise até VSLs que falharam para reaproveitar o que foi bom.
- **Onde saem as vendas:** a maior parte das conversões vem perto do fim do vídeo, não quando o botão abre — fechamento de 5–10 min após o botão aumenta conversão (#178, #140).

### 2.11 Initiate checkout (IC) e custo por IC
- **Referências:** custo por checkout ED ~US$ 10–15 (começo ~US$ 3), diabetes até US$ 40 — "se converte, fecha a conta" (#145). Regra citada por #171 (atribuída a terceiro): custo de checkout até ~10% "bom", acima de ~20% "errado" — o referencial não ficou claro (provavelmente % do ticket); trate como indicativo.
- **Uso em corte de teste:** ~10 ICs sem venda → mata o conjunto; conjunto que gastou 60–75% do CPA sem nenhum checkout → mata (#145). IC barato é motivo para dar +1 dia a um criativo sem venda (#140).

### 2.12 Conversão de checkout
- **Referências:** 25–30% ("30% é bom", native gringa, #170). Hack de exibir parcela maior na VSL e menor no checkout: +5% de conversão de checkout (#175, 1 operador). Order bump reduziu conversão de checkout e do upsell em vários testes (#178, #175, #140); no low ticket, com muito Pix, o bump é usado (#175 host).
- **Elementos que subiram conversão:** botão de compra fixo no topo + countdown na página de oferta do quiz (#139); botão acima da dobra (#159); checkout sem bump no teste e banner simples (#159 Davi).
- **Se ruim:** meio de pagamento local (seção 2.13); carregamento; bump; checkout alternativo/outra plataforma para nova amostragem (#145); congruência preço anunciado × preço no checkout.

### 2.13 Aprovação, Pix x cartão, meios de pagamento
- **Referências:** ~80% das vendas low ticket no Brasil são Pix (#159). Front de R$ 297 chega a 70/30 cartão/Pix (ideal para upsell one-click); a R$ 197 fica 50/50 ou 60/40 (#175). R$ 299 "vai muito no cartão e gera pouco Pix não pago" (#146).
- **Por que importa:** o comprador de Pix não volta à página do checkout, então o upsell one-click perde força — "não culpe o Pix", crie pontos de ascensão fora da página de obrigado (WhatsApp, e-mail, área de membros, #159).
- **Gringa:** preço em dólar no VSL global e cobrança em moeda local aumenta a aprovação de cartão (#176). Sem meio local (Blik, M-Pesa, Multicaixa...) o checkout recebe tráfego e não vende: Moçambique ~200 visitas/dia e zero vendas (#176).
- Bancos recusam mais cartão à noite: carrinho de webinar fica aberto ~26 h na prática (#178).

### 2.14 Upsell take rate
- **Referências:** "feito para você" converte 15–20% (#178); 5% → 15% ao trocar "outro curso" por carteira pronta (#140); upsell de R$ 597 converte 20–30%, média 25%, sobre front de R$ 297 — "não é normal" (#175); mentorados de 6% → 15% melhorando só a VSL de upsell (#175); upsell 3 disruptivo 13% (info global, #160). Benchmark do host: upsell bom soma **+35% ao faturamento do front** (#177). Upsell leva ROAS de ~1,5 para 2,2 e chega a 28–35% do faturamento (low ticket, #159 Davi). Contraexemplo: R$ 160k/dia com upsell que só agregava ~5% (#159).
- **Leia como conversão × ticket:** 15% de R$ 600 = R$ 90/comprador > 20% de R$ 400 = R$ 80 (#178). "Ticket médio alto com conversão ruim não quer dizer nada" (#159 Kauê).
- **Se ruim:** tipo de upsell (resultado mais rápido ou "feito para você", não "próximo passo"), VSL de upsell (acolhimento, não descredibilizar o front, 15–30 min), preço 2–3× o front, Pix (pontos de ascensão extras).

### 2.15 Ticket médio
- **Referências:** front R$ 297 → ~R$ 416 com upsell 1 (+40%) → R$ 500+ com upsell 2 (#175); front R$ 200 → ~R$ 260 no tráfego → ~R$ 300 no fim do mês (#140); 300 + 20%×600 + 12%×1.000 ≈ R$ 540 (#178).
- **Leitura:** se a oferta valida mas o lucro empata, o problema pode ser ticket médio (#159 Davi); em mentorados, a primeira correção é o upsell (#175).

### 2.16 ROAS/ROI — front, funil e com backend
- **Front sozinho:** 1,6–1,7 (info VSL BR, #178, #140); perpétuos escalados de outros: 1,2–1,3 (#140). Singapura: CPA R$ 250–260 para front de R$ 297 — praticamente empata no front (#175). Low ticket quiz: ROI 1,5–1,9 (#139), 2,5 → ~1,95 escalando de R$ 10k para R$ 80–100k/dia (#159 Davi).
- **Front + upsell:** 2–2,2 (#178), 2,2–2,4 (#140). Front com 1,6 não escala; com upsell vai a 2–2,2; casos de 1,3–1,4 que com upsell foram a 2 (#178).
- **Com ascensões/webinar:** ~3–3,5 (#178), 3,2–3,3 (#140); Elida: tráfego sozinho empata, com webinar/orgânico o dia vai a ROAS 2–3 (#146).
- **Sinal de validação:** ROI ≥1,5 na primeira rodada (#178, #160 dia 3); "achar um funil de ROI estável de 1,5–1,8 e depois apertar parafusos" (#140). Criativo de escala costuma dar ROI 3–5 já no teste (#140).
- **Por fonte:** YouTube ~1,7–1,8 em operações milionárias; TikTok 3–4 hoje (nutra EUA, #145); funil com ROAS 1,5 no Meta pode ir a 2–2,2 no YouTube (#178 host).
- **Variação diária normal:** dias de ~3 e de 1,8 no mesmo funil (#178).

### 2.17 Margem
- Expert + VSL + backend: 30–40% (#161); operações enxutas de expert: 60–70% (#140), ~67% (#178). Low ticket com backend: ~30% atingível (#159). Nutra gringa: produtor 5–10%, top afiliado 10–20% (#168); nutra BR estimado ~10% (#177 host). "10% de R$ 5 mi > 50% de R$ 10 mil" — importa o volume de lucro (#168).

### 2.18 LTV e ascensão
- **Referências:** LTV ~US$ 3.000+ com 297 → 1.000 → 2.000 (bizop EUA, #182); R$ 1.000–1.200 com front de R$ 200 (#140); R$ 3–5 mil com front de R$ 299 (#146). ~90% dos compradores do upsell compram o backend com cashback (#178). Workshop semanal para alunos: 10–15% de ~1.000 pessoas (#140); webinar: 20–25% sobre o pico ao vivo, 10–12% sobre os alunos do front (#178); webinar 10–15% (#146, #140); pitch de webinar 13% (#182). Meta de ascensão front → back: 20–25%, rumo a 35% (#140).
- **Leitura:** "quanto mais perto da compra o convite, maior o comparecimento" (#140); convite imediato com timer de ~20–25 min após o upsell (#178). A principal alavanca de ascensão é o quão rápido a pessoa tem resultado no produto anterior (#140).

### 2.19 Reembolso e chargeback
- **Referências:** 5–9% saudável com garantia de 30 dias (5% sem escala, 8–9% escalando — público mais frio e mais impulso) (#178).
- **Causas e correções:** e-mail de acesso que não chega (mande vários "aqui está seu acesso", #160); reembolsos concentrados nos primeiros 7 dias = problema de entrega/acesso (#181); promessa grande demais para o preço (#159); upsell que descredibiliza o front (#178); aula de boas-vindas com depoimentos e mapa "você está aqui" reduz o desespero de quem vê muita aula (#140); recurso que gera compra sem intenção → chargeback e punição no gateway (#159 João); vendas financiadas e vendedores que prometem demais (#182).
- **Churn de recorrência:** 50% no 1º mês → 40% → 30% melhorando o produto (#159); o mensal é público menos qualificado (recusou o anual).

---

## 3. Árvore de diagnóstico por sintoma

Antes de qualquer ramo: (1) tracking e pixel conferidos? (2) link, página e checkout carregando? (3) há amostra suficiente (seção 5)? Só então siga a árvore.

### 3.1 A campanha não gasta
- Bid cap/cost cap baixo ou conta sem dados → é comportamento esperado do bid; dias sem gasto acontecem (#145, #159). Suba o bid perto do CPA tolerável ou use campanha sem limite para comprar dados primeiro (#145).
- O algoritmo não escolhe gastar num anúncio dentro da campanha → ele provavelmente não performaria (eCTR/eCVR baixos); trate como "teste grátis" em vez de forçar (#145).
- Estrutura com bid cap toda sem gasto → criativos e/ou oferta ruins (#159 Kauê).
- Conta nova/fraca → aquecimento, conta com histórico; teste em mais de uma conta (#159, #145).

### 3.2 Gasta e não vende
1. Infra: connect rate, play rate, checkout, pixel (#168, #178).
2. Quantos criativos foram testados? Abaixo de ~10–15 decentes, não dá para culpar a VSL (#178, #140); #171 só desiste da VSL após 50.
3. **Alguns criativos vendem e outros não** → gargalo é criativo: mate os que gastaram o limite sem vender e mande nova leva.
4. **Nenhum vende** depois do volume mínimo → "o balde está furado": VSL/oferta (#178). No native: se gastou nos publishers premium (MSN, Yahoo, AOL) e não vendeu → criativo/presell; duas levas sem resultado → nova presell; se ainda nada → descarte o funil (#170). "Quando VSL e presell estavam boas, muitos anúncios vendiam; quando não, nenhum" (#170).
5. Em funil de VSL, venda chega com 1h30–2h de atraso: não corte verba na primeira hora (#168).
6. Se seguiu o protocolo (menor ticket, 2 contas, sem bump, 3 dias) e nada vendeu, "a culpa é da copy, não do tráfego" (#159 Davi).

### 3.3 Muito clique, nenhuma venda
- Clickbait ou quebra de expectativa entre anúncio e funil (comum em renda extra muito topo, emagrecimento) (#179).
- Confirme na VSL: perda de 70–80% nos primeiros 10 s = clickbait (#179); 1º minuto em ~25% com CPC muito baixo = criativo desqualificado (#178).
- Correção: criativo com isca certa e body que qualifica; 1ª frase da VSL entregando a promessa do anúncio (#179, #143).

### 3.4 Muitos checkouts iniciados, pouca compra
- Lead não qualificado: avatar/gancho atraindo curiosos (21 ICs, 1 venda com avatar ruim, #145).
- Conta nova ainda sem conversões suficientes para otimizar (#145).
- Página de oferta/checkout: botão fixo, countdown, garantia, preço/parcelamento claros, sem bump (#139, #178, #175).
- Meio de pagamento (Pix ausente ou lento, meio local na gringa, recusa de cartão à noite) (#176, #178).
- Teste outro checkout/plataforma para nova amostragem (#145).
- No quiz: interagem e não compram → problema de oferta (bônus, garantia, algo exclusivo, botão fixo, countdown) (#139).

### 3.5 Vende, mas não escala
- **ROI do front ~1,6 sem upsell** → não escala; coloque upsell antes de mexer em tráfego (#178). "Validar só o front" é o erro mais comum.
- **Gasta pouco (R$ 1–2k/dia) dentro do CPA** → falta criativo e/ou oferta melhor (#159 Kauê).
- Criativo "validado para venda" mas não "para escala" (faz 5 vendas/dia baixo e para quando sobe) → é diferente; procure outros (#160). Validado para escala = 10–20 vendas/semana com ROI, não 2–3 de sorte (#140).
- CPA tolerável baixo demais: com upsell/backend dá para pagar CPA maior e ganhar mais leilões (#146, #140 host). Recalcule o CPA máximo (seção 4).
- Ticket médio baixo → otimize upsell e ticket (A/B de 2 tickets de front × 2 de upsell, #159 Kauê).
- Pouca variação de formato/ângulo → lateralize criativos (`criativos.md` seção 8).
- Uma só fonte/mercado → YouTube, TikTok, native, idiomas (#159, #176, #170).
- Volume dá estabilidade: houve oferta que dava prejuízo abaixo de R$ 3k/dia e lucro acima (#159 Davi).

### 3.6 Escalou e o ROI despencou
- **Aumento grande demais de uma vez:** subir de R$ 10 para R$ 100 joga a campanha num público 10× maior (#159 Davi). Escale 20–30%/dia (#178, #140) ou dobre só com ROAS muito acima do alvo (#145).
- **Campanhas competindo:** duplicatas disputam o mesmo leilão (#159 Davi); no Taboola, duas campanhas iguais na mesma subconta se canibalizam (#170).
- **Saturação, do topo para baixo:** hook → criativo → página → lead → VSL → oferta → upsell (#178). Sinal: CPC e CPM subindo (#145). Primeiro troque criativos, ganchos e microleads; não reescreva a VSL (#171, #177).
- **Leilão/concorrência** quando nada intermediário mudou (play rate, CPC, retenção iguais e conversão caiu) → teste nova microlead; 1 dia ruim se segura, 2 seguidos → reduza/otimize (#170).
- Investigue a causa antes de reverter: aumento demais? criativo pior do que parecia? oferta morrendo? (#168). Reverter reativamente sinaliza ao algoritmo que está ruim.
- **Desescala gradual:** baixe na mesma cadência em que subiu; campanha que já foi vencedora não se mata — fica com R$ 30/dia e pode reescalar depois (#178).
- Davi escalou de R$ 10k a R$ 80–100k/dia com o ROI caindo de 2,5 para ~1,95 — queda esperada; "nunca de 2 para 1,5" (#159). Defina no início a queda aceitável.

### 3.7 Oferta empata (break-even)
**Divergência e quando seguir cada uma:**
- **Descartar** (#159 Kauê): "100% das ofertas que mais escalaram nasceram boas". Use em low ticket, onde testar uma oferta nova custa R$ 300–500 e 2–3 dias.
- **Olhar as pontas do funil** (#139 Xisto): não chegam/não interagem → criativo ou estrutura de conta; interagem e não compram → oferta.
- **Otimizar ticket e backend antes de descartar** (#159 Davi, #178, #140): use quando a VSL retém e converte razoavelmente e o ticket médio é baixo — um upsell leva 1,3–1,6 a 2+.
- **Mexer no topo antes de jogar fora** (#160 Eduarda, #161): microlead, gancho, headline da página, local do botão; teste ao menos 5 leads antes de descartar uma VSL de 15–20 min (#140, #178).
- **Síntese:** se o problema é de topo (CTR, 1º minuto) → criativos e leads; se é de meio (pitch) → body; se é de fundo (pós-pitch, upsell) → oferta e ticket. Se tudo está mediano e você já testou ~5 leads, ~15–50 criativos e um upsell, e segue empatando, descarte. Em VSL a taxa de acerto é ~30%: planeje 3–5 VSLs (#161).

### 3.8 Retenção da VSL despenca no início
- A lead não vende o resto do vídeo (#143). Teste **microlead antes de lead nova** (#143) e leads de ângulos diferentes (≥3, de preferência 5; #161, #178, #140).
- Congruência: faça o 1º minuto no formato e na promessa do melhor criativo; leve o avatar/repórter/elementos validados do criativo para a lead (#179, #143, #182).
- Criativo clickbait trazendo gente errada (#178).
- Palavra difícil ou técnica no começo faz o público de massa sair (#146).
- Depoimento em vídeo direto na lead derrubou retenção; prefira print no início e vídeo no fim (#178).
- Teste leads por **A/B do player** (50/50 na mesma página), não por conjuntos de anúncio — cada conjunto pega um cluster diferente e contamina (#140). Microleads: campeã com 70% do tráfego e duas desafiantes com 15/15 (#177).

### 3.9 Queda brusca num trecho específico
- Depoimento mal colocado (#178 host).
- Nome de ingrediente/método que faz a pessoa ir ao Google → minigancho antes ("antes de você pesquisar, daqui a pouco te mostro o jeito certo", #178 host).
- Elemento cultural que não faz sentido para o público (universidade desconhecida, nome estrangeiro em depoimento) (#176).
- Contradição entre o que a oferta entrega e o mecanismo vendido: queda de ~20% no ponto da 1ª entrega (#176).
- Product buildup fraco: trocar só aquele trecho melhorou a retenção da VSL mais escalada de #143.
- **Técnica avançada (#178 host):** 1 p.p. de retenção no meio ou perto do pitch vale mais que 1 p.p. na lead, porque quem passou da lead é mais qualificado. Ranqueie as maiores quedas segundo a segundo **depois da lead** e otimize esses trechos, um de cada vez.

### 3.10 Checkout com tráfego e sem venda
- Meio de pagamento (Pix; meios locais na gringa; plataforma que só aceita cartão) (#176).
- Carregamento, erro de link ou de produto.
- Preço no checkout diferente do anunciado de forma negativa (o inverso, preço menor que o anunciado, aumentou conversão, #175).
- Order bump gerando objeção (#140, #178).
- Plataforma/checkout ruim → checkout B (#145).

### 3.11 Reembolso alto
- Veja **quando** o reembolso acontece: maioria nos primeiros 7 dias → entrega/acesso não chegou (#181).
- Promessa grande demais para o preço, excesso de bônus inverossímil (#159).
- Upsell que descredibiliza o front (#178).
- Compra sem intenção (botões, cobranças automáticas confusas) → chargeback (#159).
- Escala aumenta reembolso naturalmente (5% → 8–9%, #178); acima disso, investigue.
- Correções: múltiplos e-mails/WhatsApp de acesso (#160), aula de boas-vindas (#140), curso curto no front que gera identificação e "segura o reembolso" (#178), suporte ativo.

---

## 4. Unit economics

### 4.1 Fórmulas
Defina por comprador do front:
- **Receita bruta por comprador (RB)** = ticket + Σ(preço_bump × take_bump) + Σ(preço_upsell × take_upsell) + backend médio no horizonte aceito.
- **Receita líquida por comprador (RL)** = RB × (1 − taxa_plataforma − imposto − reembolso) − custo variável por venda − comissões.
- **CPA de break-even** = RL.
- **CPA máximo para margem m** (sobre a receita líquida) = RL × (1 − m).
- **ROAS de front de break-even** (o que o gerenciador mostra) = ticket ÷ CPA_break-even. **ROAS de front-alvo** = ticket ÷ CPA_máximo.
- **ROAS do funil de break-even** = RB ÷ CPA_break-even. Sem custos fixos por venda, simplifica para 1 ÷ (1 − taxas − imposto − reembolso).
- **Imposto sobre mídia** (Meta BR ~12–13%, #145): custo real de mídia = gasto × 1,12–1,13. Inclua antes de comparar com o break-even.
- **Câmbio**: se o preço é em US$ e o gasto em R$, multiplique a receita pelo câmbio (o script aceita `--cambio`). Considere IOF/spread e taxa de saque.
- **Lucro diário** = (investimento ÷ CPA) × RL − investimento.
- **Ticket médio efetivo** = RB sem backend. Compare ofertas por **conversão × ticket médio**, não por um dos dois (#159 Kauê, #175).
- **Receita por visita (RPV)** = faturamento ÷ visitas (ou views de página). Exemplo de #178: R$ 1.000 gastos, 1.000 views, R$ 5.000 faturados → RPV R$ 5. Pagando R$ 2,50 por view, ROI 2; pagando R$ 5, ROI zero. **Custo máximo por visita** = RPV ÷ ROAS-alvo; **CPC máximo** ≈ custo máximo por visita × connect rate.
- **Upsell**: valor por comprador = preço × take (15% × R$ 600 = R$ 90 > 20% × R$ 400 = R$ 80, #178).

### 4.2 Exemplo resolvido (estilo #178/#175)
Front R$ 297, upsell R$ 597 a 25%, upsell 2 R$ 797 a 10%, taxa da plataforma 7%, imposto 6%, reembolso 7%.
- RB = 297 + 149,25 + 79,70 = **R$ 525,95**.
- RL = 525,95 × 0,80 = **R$ 420,76**.
- CPA break-even ≈ R$ 421 → ROAS de front de break-even = 297 ÷ 421 ≈ **0,71**.
- Para margem de 30%: CPA máximo ≈ R$ 295 → ROAS de front-alvo ≈ **1,0**.
- Com imposto de mídia de 12,5%, o CPA no gerenciador precisa ser ≤ 295 ÷ 1,125 ≈ R$ 262.
É por isso que o Singapura opera "empatado" no front (CPA R$ 250–260 para R$ 297) e lucra no ticket médio e no backend (#175). Confirme com `calc_funil.py`.

### 4.3 Quanto pagar por cliente
- **Pague pelo funil, não pelo front.** Pagar CPA maior graças ao upsell/backend faz ganhar mais leilões; o lucro por venda cai, mas volume e lucro total sobem (#140 host). Elida aceita CPA de R$ 300–500 num front de R$ 299 porque o funil devolve R$ 3–5 mil (#146). "Só se preocupa com CPA muito barato quem não sabe fazer backend" (#146).
- **Divergência:** Tiago (#161) defende que a VSL de front tem de dar lucro sozinha; quem roda empatado depende de um backend que pode falhar. **Síntese:** conte no CPA máximo só o que é **provado e recebido dentro do seu ciclo de caixa** — upsell imediato sempre; webinar/ascensão quando já houver histórico de conversão e o dinheiro entrar em dias, não meses. Backend incerto ou de longo prazo é bônus, não base para lance. Quanto menos caixa, mais perto do break-even de front + upsell você deve ficar.
- **Sensibilidade ao ticket** (#140): com ticket médio de R$ 260, CPA de 90 ou 110 "não faz muita diferença"; com front de R$ 40 e CAC de R$ 20 (ROI 2), CAC de R$ 30 já quebra. Front muito barato tem margem de erro mínima.
- **Produto caro direto não escala:** R$ 1.000–2.000 direto no tráfego frio pede CAC de R$ 500–1.000 para ROI 2 (#178, #140). A lógica é comprar o cliente barato no front e subir o LTV.
- **Faixas de ticket que funcionam:** VSL de front R$ 197–497, ideal R$ 297–397 (#161); low ticket R$ 17–97 (#139, #159, #179); gringa espanhol US$ 7–27, inglês US$ 7–97, francês € 27–37 escalando (#176). Teste sempre: R$ 27 → R$ 17 subiu o ROI de 1,5 para 1,8 (#139); US$ 29 lucrou mais que 37/39 nos EUA (#160).

### 4.4 Meta de investimento vs meta de faturamento
- Controle o que você controla: **investimento** (#159 Davi). Investimento-alvo = faturamento-alvo ÷ ROAS esperado. Com ROI 2 e meta de R$ 100k/dia, o orçamento do dia precisa somar R$ 50–55k já nas primeiras horas.
- Lucro-alvo → investimento: investimento = lucro-alvo ÷ (ROAS × margem líquida por real faturado − 1). Use o script com `--invest` para várias faixas.
- Para R$ 400k/dia de faturamento um afiliado precisa de R$ 200–300k/dia de mídia (ROAS menor, #170).
- **Escala de segurança:** "quando fizemos 100 mil/dia, tinha que bater 200, porque se cair, cai para 150" — suba métricas (upsell, conversão) antes que a performance caia, porque ela sempre cai (#175).
- Margem e volume: com margem de 10%, R$ 100k de lucro/mês exige ~R$ 1 mi de faturamento (#168); estancar vazamentos (reembolso, ferramentas, taxas) vale mais que vender mais quando a margem é baixa (#181).

---

## 5. Regras de decisão de teste

### 5.1 Quanto gastar antes de julgar
| Objeto | Regra citada | Contexto |
|---|---|---|
| Criativo (padrão) | ~1 ticket: meio ticket/dia por 2 dias | Info R$ 297 (#178); white R$ 200 (#140) |
| Criativo, corte | ~1 ticket sem venda → desliga; IC barato dá +1 dia | #140 |
| Criativo, corte | ~1,5 ticket sem venda → desliga | Low ticket com bid cap (#159 Kauê) |
| Criativo, orçamento alto | Sobe com R$ 200–300 (ticket R$ 39), corta com R$ 30–35 gastos, reativa no dia seguinte se secundárias boas | Low ticket (#159 Davi) |
| Criativo, 3 dias | ~R$ 600 por criativo (3 conjuntos de ~2× ticket) | Info global US$ 19–25 (#160) |
| Criativo TikTok | ~meio CPA (≈US$ 50) nutra; ~US$ 20 low ticket | #145 |
| Lead de VSL | ~2 tickets (R$ 300–400) | #140 |
| VSL | R$ 1–2 mil já mostra se vai; R$ 2–3 mil valida | #178, #161 |
| Oferta low ticket | R$ 300–500 | #139, #159 |
| Oferta como afiliado | pack de 30–50 anúncios; caixa mínimo ~R$ 100 mil para operar | #168 |

Princípio: o teste custa no máximo um ticket por criativo; "se fosse bom mesmo, teria ido bem com 1 ticket" — aceite matar alguns bons por cluster ruim, há sempre mais chegando (#140). "Investir R$ 20 e perguntar por que não vendeu não é teste" (#159 Davi).

### 5.2 Quantos dias
- **Não decida no dia 1** em funil de VSL: dia 1 "compra métricas" (#160); variação diária grande (ROI 1,8 a 3 no mesmo funil, #178) — 2 dias diluem um dia ruim.
- Regras de corte por dia (#160): dia 2 sem venda morre; dia 3 sem ROI ≥ 1,5 morre; dia 4 pré-escala (dobra e isola em CBO), abaixo de ROI 1 morre.
- Regras após 1 ticket em 2 dias (#178): 2+ vendas → pré-escala (+20–30%); 1 venda → mais 1 dia; 0 → corta.
- Mínimo de 3 dias para validar oferta (#159 Davi); low ticket de sexta a domingo (#139).
- **Exceções que decidem no dia 1:** low ticket, onde um criativo que paga os outros quatro no 1º dia indica oferta forte (#139); conta com pixel já aquecido sem nenhuma conversão no dia 1 → corta (#145).
- A/B de VSL/lead: ≥5 dias, decisão em ~1 semana (#160).
- TikTok otimiza em 1–2 dias; não deixe oferta ruim rodando 7 dias (#145). Google/YouTube: janela de 7–15 dias, 20–40 conversões para estabilizar CPA (#145).
- Leitura de tendência em massa: janela móvel de 7 dias anotada no dia da mudança e comparada no dia seguinte (#178). Mexa no máximo 1 vez por dia, +20–30% (#140, #178).
- Janela de conversão: com VSL longa a venda chega 1h30–2h depois do clique — não corte nas primeiras horas (#168); no native, vendas se concentram 11h–16h: não julgue antes das 16h (#170).

### 5.3 Amostra e como dividir tráfego
- A/B de página/VSL com tráfego dividido **50/50 ao mesmo tempo**, não "troquei e vi se melhorou" (#159).
- Teste leads pelo **A/B do player**, não por conjuntos de anúncio (clusters contaminam, #140). Uma lead morta no tráfego após 2 dias revelou-se vencedora no A/B do player.
- Não teste variantes demais ao mesmo tempo: com mais de 5–8 leads, cada uma pega ~6% da verba e demora para juntar dado (#178). Microleads em 70/15/15 (#177).
- Validação de escala ≠ validação de venda: 10, 15, 20 vendas na semana com ROI, não 2–3 compradores de sorte (#140, #160).
- Métricas do topo ganham significância antes das de baixo (#178): use-as para decidir rápido sobre leads, nunca sobre lucro.
- TikTok: "clusters de otimização" — a conta dá boost ao bater 10–20 conversões e de novo em 30, 40, 50+ (#145).

### 5.4 Aleatoriedade de conta, dia e cluster
- Conta de anúncio "impacta 100% na validação": teste em **no mínimo 2 contas** com o mesmo investimento (#159 Davi); suba remessas importantes nas melhores contas (#143).
- Dia da semana importa por nicho: domingo com CPC caro em algumas ofertas, segunda/terça melhores em renda extra, terça negativa em nutra EUA no TikTok (#143, #171, #145). Mapeie no 1º mês.
- Conta nova: teste de estrutura (ABO, CBO, Advantage+, 1-3-1 vs 1-1-1) por 3 dias com o mesmo criativo antes de testar criativos; escolha a "menos pior" (#139).
- Isole variáveis da oferta no teste: menor ticket que faça sentido, sem order bump, banner simples (#159 Davi).
- Mude uma variável por vez (#143). Um teste A/B nunca isola 100% — por isso o controle do que é controlável é rígido (#143 João).

### 5.5 Quando descartar
- VSL: ~30% de acerto; 3–5 VSLs para acertar uma lucrativa (#161); ≥5 leads antes de descartar (#178: leads 4 e 5 escalaram depois de 1–3 empatarem; #140: a VSL de R$ 3 mi/mês validou com 1 de 5 leads).
- Criativos: 10–15 decentes sem nenhum validar → é VSL (#178, #140); até 50 (#171).
- Native: 2 levas + nova presell sem resultado → descarte (#170).
- Low ticket: oferta que empata após variações e criativos novos → jogue fora (#159 Kauê); teste 5–7 ofertas no mesmo nicho (#159, #139).

---

## 6. Tabela-mestra de benchmarks

Contexto entre parênteses. Ticket e mercado mudam tudo: compare dentro de contextos parecidos.

| Métrica | Valor | Contexto | Fonte |
|---|---|---|---|
| Hook rate | 20–25% ruim; 60% bom | Info VSL BR R$ 297 | #178 |
| Hook rate | 40–50% bom; 30% ok; <30% ruim | Bizop EUA | #182 |
| Hook rate B-roll orgânico | 60–70% | Bizop EUA | #182 |
| Hook rate com react | 20% → 30% → 60% | White investimentos BR | #140 |
| Play rate do criativo | >80% | Todos os nichos (1 operador) | #179 |
| CTR campeão | 4,5–5% a R$ 50k/dia | Renda extra BR | #175 |
| CTR campeão vs desafiante | 3,6% vs 1,2% | White renda extra | #171 |
| CTR estático para webinar | 5–6% | Bizop EUA | #182 |
| CTR imagem + quiz (nutra antigo) | 17% (não comparar com vídeo) | Nutra, host | #179 |
| CPC | R$ 0,40–0,50 com "teste gratuito"; R$ 0,80–0,90 sem | Low ticket quiz BR | #139 |
| CPC | R$ 0,50 (crochê/católico) a R$ 3–4 | Info VSL BR | #178 |
| CPC Taboola | US$ 0,03–0,05 | Native EUA | #170 |
| CPC TikTok | ED US$ 0,02–0,06; diabetes US$ 0,70–1+ | Nutra EUA | #145 |
| Custo por checkout TikTok | ED US$ 10–15; diabetes até US$ 40 | Nutra EUA | #145 |
| Etapa 1 do quiz | >50% passam (mercado); >70% (jejum) | Low ticket BR | #159 |
| Queda por etapa do quiz | ~1–2% após a etapa 2 | Low ticket BR | #159 |
| Conclusão de quiz de 6 perguntas | 90% | Bizop EUA | #182 |
| Play rate VSL | 98% com quiz; ~50% TikTok sem presell; 90% upsell | Vários | #182, #145, #178 |
| Retenção 1º minuto | 78% escalada; >65–70% escala; <60% complexo; 40% perdido | Info VSL BR | #178 |
| Retenção 1º minuto | ~60% bom; ~30% ruim | Nutra BR | #143 |
| Retenção 1º minuto | 65–70% → 81% (lead Einstein) | White investimentos | #140 |
| Retenção 1º minuto | 80–88% com quiz | Bizop EUA | #182 |
| Lead (duração) | 1,5–2,5 min; ~700 palavras nas que mais escalaram | Info BR | #178, #175 |
| Retenção no pitch | 25% aos 33–35 min; 33% aos 20 min | Info VSL BR | #178 |
| Retenção no pitch | 22–23% aos 38 min | Renda extra BR | #175 |
| Retenção no pitch | 38% aos 40 min | Info emagrecimento BR | #177 |
| Retenção no pitch | 5–6% conta nova, ≤15% escalado (ED >1h); ~30% diabetes | Nutra EUA, TikTok | #145 |
| Retenção no pitch | ~10% nas VSLs enterprise mais escaladas (~1h10) | VTurb, host | #179 |
| Retenção no pitch (upsell) | 80% (50% é ruim) | Info BR | #178 |
| Conversão pós-pitch | 10–14%; 5% = oferta ruim | Info R$ 297 | #178 |
| Conversão da VSL | 4,8% | White R$ 197 | #140 |
| Conversão da VSL | ~2% das views únicas | Native EUA | #170 |
| Conversão de quem inicia a VSL | 7,8% | Bizop EUA com software parceiro | #182 |
| Conversão de checkout | 25–30% | Native EUA | #170 |
| Hack de parcela menor no checkout | +5% de conversão | Renda extra BR (1 operador) | #175 |
| Pix no low ticket | ~80% das vendas | Low ticket BR | #159 |
| Cartão/Pix | 70/30 a R$ 297; 50/50–60/40 a R$ 197 | Info BR | #175 |
| Upsell "feito para você" | 15–20% | Info BR | #178 |
| Upsell | 5% → 15% (curso → carteira pronta) | White investimentos | #140 |
| Upsell R$ 597 | 20–30%, média 25% | Renda extra BR, front R$ 297 | #175 |
| Upsell disruptivo (3º) | 13% | Info global | #160 |
| Upsell bom | +35% sobre o faturamento do front | Host | #177 |
| Upsell no low ticket | ROAS 1,5 → 2,2; 28–35% do faturamento | Low ticket BR | #159 |
| Ticket médio | R$ 297 → ~R$ 416 → R$ 500+ | Renda extra BR | #175 |
| Ticket médio | R$ 200 → R$ 260 (tráfego) → R$ 300 (mês) | White investimentos | #140 |
| ROAS front | 1,6–1,7 (outros perpétuos: 1,2–1,3) | Info VSL BR | #178, #140 |
| ROAS front + upsell | 2–2,2 / 2,2–2,4 | Info VSL BR | #178, #140 |
| ROAS com ascensões | ~3–3,5 / 3,2–3,3 | Info VSL BR | #178, #140 |
| ROI low ticket | 1,5–1,9; recorde R$ 180k/dia a ROI 1,9 com R$ 17 | Low ticket quiz BR | #139 |
| ROI em escala | 2,5 → ~1,95 de R$ 10k a R$ 80–100k/dia | Low ticket BR | #159 |
| ROI de validação | ≥1,5 | Info BR / info global | #178, #160 |
| ROAS por fonte | YouTube 1,7–1,8; TikTok 3–4 | Nutra EUA | #145 |
| ROAS país a país vs global | ~2,0 → 2,2–2,3 | Info global | #176 |
| CPA vs front | R$ 250–260 para R$ 297 | Renda extra BR | #175 |
| CPA tolerado | R$ 300–500 para R$ 299 (LTV R$ 3–5 mil) | Info BR | #146 |
| CAC | ~R$ 90 para R$ 200 | White investimentos | #140 |
| CPA de afiliado nutra | US$ 260 (produtor que não paga) | Nutra EUA | #177 |
| LTV | ~US$ 3.000+ | Bizop EUA | #182 |
| LTV | R$ 1.000–1.200 | White investimentos | #140 |
| Ascensão upsell → back (com cashback) | ~90% | Info BR | #178 |
| Webinar (conversão) | 20–25% do pico ao vivo; 10–12% dos alunos | Info BR | #178 |
| Webinar (conversão) | 10–15% | Info BR | #146, #140 |
| Webinar pitch | ~13%; 60% das vendas na sessão de FOMO | Bizop EUA, US$ 1.000 | #182 |
| Comparecimento webinar | gravado diário 60–70% vs ao vivo semanal 40–50% | Bizop EUA | #182 |
| Comparecimento webinar diário | 40–50% dos inscritos | White BR | #140 |
| CTR convite WhatsApp | 78% (API oficial); 15% comum vs ~50% "comunicado oficial"; 95% confirmação | Info BR | #178, #140 |
| WhatsApp na recuperação | +20% de faturamento (ROI ~5 sobre a API); e-mail +5%; área de membros +3% | Low ticket BR | #159 |
| Back redirect + oferta de recuperação na pausa | ~+15% de faturamento | Low ticket BR | #159 |
| Reembolso saudável | 5–9% (garantia 30 dias) | Info BR | #178 |
| Churn mensal 1º mês | 50% → 40% → 30% | App low ticket BR | #159 |
| Margem | 30–40% | Expert VSL BR | #161 |
| Margem | 60–70% | Expert enxuto BR | #140, #178 |
| Margem | ~30% | Low ticket com backend | #159 |
| Margem | produtor 5–10%; afiliado 10–20% | Nutra gringa | #168 |
| Imposto Meta sobre mídia | ~12–13% | Brasil | #145 |
| Taxa de acerto de VSL | ~30% | Info expert BR | #161 |
| Taxa de acerto de criativo | ~40% passam a fase 1; ~20% escalam | Info BR | #178 |
| Assertividade de copywriter | <50% dos anúncios com ≥1 venda = ruim; 80% excelente | Nutra | #168 |
| Concentração de resultado | 5 de ~2.000 criativos = metade do lucro; 20 = ~80% do faturamento | Info BR | #178 |
| Escala diária | +20–30%/dia | Info BR, white | #178, #140 |
| Escala TikTok ABO | ROAS >3 dobra; <3 +30% a cada 2h; 1,3 não mexe | Nutra EUA | #145 |
| Escala Taboola | +20–40% por venda no CPA/hora; reset diário (1k → 10k → 2k) | Native EUA | #170 |

---

## 7. Erros comuns de leitura

- Otimizar métrica secundária contra a venda (headline com mais interação e menos conversão, #159).
- Julgar VSL por retenção em vez de conversão (#143, #175).
- Comparar conversão de VSLs com preços diferentes sem converter em receita por visita (#175).
- Validar o front sem upsell e concluir que "não escala" (#178).
- Culpar o criativo quando o connect rate/carregamento derrubou o tráfego (#168), ou culpar a VSL quando foi o CPM/CTR que piorou (#171).
- Reescrever a VSL quando bastava lead/microlead/criativo (#171, #177, #182).
- Decidir no dia 1 ou nas primeiras horas de um funil de VSL (#160, #168).
- Testar lead por conjunto de anúncio (#140); testar com 1 conta só (#159).
- Usar benchmark de outro nicho/ticket como regra; o benchmark principal é o seu histórico (#171). Números do mercado servem de ordem de grandeza (#175 critica "regra cagada" de tempo de VSL e retenção).
- Ignorar imposto sobre mídia, taxas, reembolso e câmbio no break-even (#145, #160).
- Contar backend incerto como receita certa no lance.
- Olhar retenção da VSL por conta em vez de por campanha/criativo (média de 9% escondendo uma campanha com 20%, #145).
- Reagir a um dia ruim: 1 dia ruim se segura; 2 seguidos pedem ação (#170).

---

## 8. Roteiro de análise (para o modo análise)

1. **Contexto**: nicho, mercado, ticket do front, estrutura do funil (quiz/VSL/presell, upsells, backend), fonte de tráfego, há quanto tempo roda, o que mudou recentemente.
2. **Números mínimos a pedir**: investimento (com e sem imposto), faturamento por produto, nº de vendas do front, CPA, take de cada upsell, taxas da plataforma, imposto, reembolso, e por etapa: CPM, CTR, CPC, connect rate, play rate, 1º minuto, retenção no pitch e minuto do pitch, cliques no botão, ICs, conversão de checkout, Pix/cartão.
3. **Rode `calc_funil.py`** para obter break-even, CPA máximo e projeção.
4. **Fatie o funil** de cima para baixo comparando com o histórico do usuário e, na falta dele, com a tabela da seção 6 (mesmo contexto).
5. **Nomeie um gargalo principal** (o que mais custa dinheiro), use a árvore da seção 3 e proponha **um** teste com hipótese, métrica de sucesso, orçamento e prazo (seção 5).
6. Diga explicitamente o que **não** mexer ("respeita a conversão").
