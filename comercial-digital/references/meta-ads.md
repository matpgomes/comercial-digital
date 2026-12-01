# Meta Ads para produto digital (2026, pós-Andromeda)

Manual operacional de Meta Ads (Facebook/Instagram) para funis de resposta direta: VSL, quiz, low ticket, infoproduto com expert, nutra, app. Vale para Brasil e gringa. Os números vêm de operadores que escalam de 6 a 9 dígitos; cada um carrega contexto (ticket, nicho, mercado). Benchmark sem contexto engana, então leia o contexto antes de copiar o número.

## Sumário
1. O papel do gestor pós-Andromeda
2. Regras de consenso (as que quase todo mundo segue)
3. Antes de validar: isolar variáveis
4. Estruturas de teste (cardápio)
5. Regras de corte
6. Pré-escala
7. Escala: as ferramentas
8. Divergências entre operadores e quando usar cada lado
9. Worldwide por idioma
10. Aquecimento (Hammer ads) e remarketing
11. Rastreamento e leitura de dados
12. Contas, redundância e rejeições
13. Erros comuns
14. Playbook: semana 1 de uma oferta nova
15. Como auditar uma conta/campanha

---

## 1. O papel do gestor pós-Andromeda

O Andromeda (sistema de entrega da Meta que se consolidou em 2025) deslocou o trabalho de "configurar público" para "alimentar o algoritmo com criativos diferentes entre si". Entenda o raciocínio antes das táticas:

- **O criativo é a segmentação.** Interesse, lookalike e exclusões perderam peso; o que o anúncio diz, mostra e quem aparece nele decide para quem a Meta entrega. "O que segmenta os anúncios é o que você diz no anúncio" (#182). Antes se usavam interesses como TV Globo ou Ana Maria Braga para achar mulheres mais velhas; hoje isso é feito com formato, gancho e avatar do criativo (#179). Formato muda o "lago" onde você pesca: podcast puxa homem e negócios; skincare de toalha na cabeça mudou o público de um operador de 80% para 60% masculino (#179, #171).
- **Público aberto.** Rode aberto (idade/gênero/país mínimos). Isso tira uma variável do teste e deixa a máquina achar o comprador (#178, #140, #182, #145). Quem roda aberto há anos diz que o Andromeda "não mudou nada, até melhorou" (#178).
- **Anúncios de ICP.** Para direcionar sem segmentação, chame o perfil na primeira frase: "se você trabalha em tempo integral só para pagar o carro dos sonhos…", "se você trabalha com seguro de vida…" (#182). Agrupe criativos por conceito/perfil para ler qual fatia responde.
- **~70% do resultado está fora do gerenciador.** Criativo, oferta e ticket pesam ~70%; botões e estrutura ~30% (#159 Davi). O gestor que só configura virou "o cara que aperta botão". O gestor que vale dinheiro em 2026 é **gestor de criativos**: lê métricas, propõe variações de formato/ângulo/copy ao copywriter, decide em que conta e dia subir (#159, #143, #168). "O copywriter é o novo gestor de tráfego" (#159).
- **Diversidade > repetição.** A Meta quer ativos pouco parecidos. Variar só o gancho ou trocar legenda rende cada vez menos; variar **formato** e **corpo** rende mais (#171, #145). Por isso o teste de validação usa ideias diferentes, não 5 cópias com hooks trocados (ver §8).
- **A máquina sabe o que não vai performar.** Segundo relatos de gringos, a Meta tem expectativa de CTR e conversão por anúncio (eCTR/eCVR). Ad que não recebe gasto dentro da campanha e é isolado para "forçar" quase sempre não performa: trate como teste grátis e siga (#145).
- **Tendência 2026:** em vez de caçar um supercriativo que aguenta mil duplicações, consolidar **vários winners medianos** numa campanha, cada um gastando um pouco todo dia (#145).

Mesmo assim, estrutura ainda conta. "CBO, ABO e Advantage+ funcionam; cada conta é individual" (#139). O que mudou é que a estrutura virou ferramenta para testar volume de criativo e controlar CPA, não mais o lugar onde se ganha o jogo.

## 2. Regras de consenso

São as regras citadas por vários operadores, de nichos e tickets diferentes. Trate como fortes.

1. **A métrica de decisão é venda/ROI.** CPC é secundária, hook rate é terciária. Um CPC ruim com ROAS 3 está ótimo (#143, #140, #178, #179). Métricas intermediárias servem para diagnosticar *por que* um vencedor trava, não para decidir quem venceu.
2. **Teste custa ~1 ticket por criativo, no máximo ~1,5 ticket sem venda.** Varia a estrutura, mas o teto de perda por ideia é parecido (#178, #140, #159, #160).
3. **Mínimo de 2–3 dias antes de julgar.** Um dia só tem variância demais (dias de ROI 3 e dias de 1,8 na mesma campanha) (#178, #159, #160, #145).
4. **Nunca desligue o que dá ROI.** A campanha de teste que vende vira campanha de escala; muitas das maiores campanhas são as 1-3-1 de teste com R$30–40 mil/dia (#178, #140). "Respeite a conversão" (#143, #140).
5. **Suba orçamento gradualmente: +20–30% por dia** na escala vertical (#178, #140, #160 na pré-escala, #145). Saltos de 10× jogam a campanha num público 10× maior e derrubam o ROI (#159).
6. **Volume de criativo é o motor.** Se 10–15 criativos decentes não validam, o problema é VSL/oferta, não tráfego (#178, #140, #182, #177).
7. **Com VSL, a venda chega atrasada** (~1h–2h depois do clique). Não corte verba nas primeiras horas sem venda se as métricas de topo estão sadias (#168, #145).
8. **Teste em mais de uma conta.** Conta ruim mata oferta boa (#159, #143, #168).

## 3. Antes de validar: isolar variáveis

Objetivo: quando a oferta falhar, saber **por quê**. Se o teste mistura preço alto, order bump, conta ruim e um dia só, a conclusão vira palpite. Checklist (#159 Davi, com complementos):

- [ ] **Ticket: o menor que faça sentido** para o produto (low ticket ~R$27; VSL R$47–97 no teste do Davi). Elimina "será que foi o preço?". Alternativas: lançar já com 3 tickets em A/B no player ou na página (#139, #160) ou começar no ticket que o mercado usa (#159 Kauê). Ver §8.
- [ ] **≥2 contas de anúncio** com o mesmo investimento. "A conta impacta 100% na validação."
- [ ] **Sem order bump** e checkout limpo. Bump cria objeção ("não estava incluso?") e, em vários relatos, derruba conversão do checkout e do upsell (#159, #178, #140, #175).
- [ ] **ABO e CBO** nas duas contas, com valor baixo (ou faça antes o teste de estrutura, §4.6).
- [ ] **Dia da semana escolhido.** Cada nicho tem dias melhores: low ticket BR testa sexta a domingo ("mais gente em casa") (#139); renda extra vende pior no fim de semana, então sobe segunda/terça (#171); em algumas ofertas o CPC de domingo é caro (#143). No primeiro mês você mapeia os seus.
- [ ] **Mínimo de 3 dias** de dados. "Investir R$20 e perguntar por que não vendeu" não é teste.
- [ ] **Tracking validado** (pixel + API de conversões disparando compra com valor; §11) e **connect rate** da página conferido: página lenta mata metade do tráfego e o gestor culpa o criativo (#168).
- [ ] **Funil completo no ar, com upsell.** Front sozinho com ROI 1,6 não escala; com upsell vai a 2–2,2. Validar "só o front" é o erro mais citado (#178).

Regra de fechamento: se tudo isso foi respeitado e nada vendeu, "a culpa é da copy, não do tráfego" (#159).

**Orçamento de validação (referências de operadores):** low ticket ~R$300–500 por oferta (#139, #159); VSL de infoproduto R$1–3 mil já mostra se vai ou não (#178, #161); oferta gringa com dólar exige mais caixa (um casal gastou ~R$90–100 mil até validar nos EUA) (#177).

## 4. Estruturas de teste (cardápio)

Não existe estrutura certa universal; existe a que funciona na sua conta. Escolha uma, rode com disciplina e mude só se os dados pedirem.

### 4.1 ABO 1-3-1 a ~2× ticket (#160, info global US$19–29)
- 1 campanha por criativo, **3 conjuntos idênticos com o mesmo anúncio**, cada conjunto ~2× o ticket/dia (R$200 no caso).
- Por que 3 conjuntos: cada um pega uma fatia diferente do público aberto; um deles pode achar o cluster bom.
- Por que orçamento alto e **subir às 2h–2h30 (BRT)**: às 8–10h já há gasto e sobra verba para os picos de consumo.
- Sobe em levas de ~7 criativos; quer 5 validados para escalar.
- Custo: ~R$600 por criativo em 3 dias, mas com vendas no caminho.

### 4.2 CBO 1-3-1 a ½ ticket (#178, VSL R$197–297)
- 1 campanha CBO por criativo, 3 conjuntos idênticos de público aberto, o mesmo anúncio em cada.
- Orçamento **½ ticket/dia por 2 dias** = 1 ticket gasto. Nome: data + ADxx + [TESTE] 1-3-1.
- Taxa de acerto relatada: ~40% passam a fase 1; ~20% seguem escalando.
- Variante ABO "gaveta" (#140): cada criativo com ½ ticket/dia em ABO, 2–3 dias.

### 4.3 Um corpo com 5 ganchos por conjunto (#159 Kauê)
- ABO, **um conjunto = 1 corpo com seus 5 ganchos**, 1 ticket por conjunto por 2 dias.
- Lógica: a Meta gasta no melhor gancho; o custo de teste caiu mais da metade e o mesmo budget testa o dobro de criativos.
- Variante de Davi (#159): 6 corpos × 3 ganchos, cada conjunto com os 3 ganchos do mesmo corpo, ~⅓ do ticket por conjunto.
- Atenção: há quem considere gancho variado sobre o mesmo corpo desperdício na validação (§8).

### 4.4 CBO bid cap em 2 contas (#159 Kauê, 2026)
- Lançamento com ~25 criativos em **CBO com limite de lance**, **duas campanhas em duas contas** com os mesmos criativos: uma com **bid = ticket**, outra com **bid = CPA máximo ideal**.
- Por quê: alguns criativos só performam perto do ticket, outros perto do CPA ideal; e o bid impede gasto em criativo ruim, permitindo testar muito volume.
- Orçamento **~10× o ticket por campanha/dia**, mínimo 2 dias. Criativo com ~1,5 ticket gasto sem venda sai; os que vendem ganham variações.
- Leitura: **não gasta** → criativo/oferta ruins; **gasta e não vende** → otimizar e matar criativos; **gasta pouco dentro do CPA** → falta criativo ou oferta melhor.

### 4.5 Campanha vertical "1 anúncio por conjunto" (#168, nutra gringa)
- 1 campanha ABO; cada anúncio novo ganha um conjunto próprio (até ~250), US$100–300 por conjunto. Vendeu, aumenta; não vendeu, pausa.
- Exige alguém otimizando o dia inteiro. Foi a que mais escalou numa operação de R$1 mi/dia.

### 4.6 Teste de estrutura em conta nova (#139)
Faça raramente: conta nova ou queda forte de performance.
1. Pegue **o mesmo criativo** (de preferência já validado).
2. Suba em **ABO, CBO e Advantage+**, em 1-3-1 e 1-1-1 (≈6 campanhas), por 3 dias.
3. Escolha **a menos pior** (ex.: mais initiate checkout), não precisa ser lucrativa.
4. As próximas levas de criativo vão só nessa estrutura.

Por quê: a mesma oferta voltou a escalar saindo de CBO para ~20 campanhas ABO de baixo orçamento; e em outra fase o inverso. A conta dita, não a moda (#139).

## 5. Regras de corte

Corte rápido o que não vai dar e proteja o que vende. Exemplos de réguas usadas (adapte ao seu ticket):

| Régua | Regra | Fonte |
|---|---|---|
| Por dia (ABO 1-3-1) | D1: só compra métricas, não decide. D2: conjunto sem venda morre. D3: precisa ROI ≥1,5. | #160 |
| Por gasto em tickets | 1 ticket gasto sem venda → desliga. Exceção: custo de initiate checkout muito bom → +1 dia. 1 venda → mais ~2 dias. | #140, #178 |
| Por gasto (bid cap) | ~1,5 ticket sem venda → desliga. | #159 |
| Por resultado em 2 dias | 2+ vendas (ROI ≥2) → pré-escala; 1 venda → 3º dia; 0 → corta. | #178 |
| Criativo com orçamento alto | Testa já com R$200–300/dia, corta com R$30–35 gastos sem resultado e reativa no dia seguinte se as secundárias forem boas. | #159 Davi |
| ROI mínimo | Validação = ROI >2 (vendeu 2–3). Criativo de escala costuma abrir com ROI 3–5 no teste. | #140 |

Lógica por trás: o corte por gasto limita a perda a ~1 ticket por ideia; o corte por ROI garante que o que sobrevive tem margem para aguentar escala (que sempre derruba o ROI). Aceite matar alguns bons por azar de cluster: o custo de oportunidade é menor que manter perdedores, e há mais criativos chegando (#140).

**Validação em dois níveis** (#160, #140): "validado em venda" (vende no orçamento baixo) ≠ "validado em escala" (aguenta orçamento). Há criativos que fazem 5 vendas/dia baratas e travam quando sobe. Validado para escala = 10–20 vendas na semana com ROI, não 2–3 compradores de sorte (#140).

## 6. Pré-escala

O que validou precisa provar que aguenta mais verba sem quebrar o CPA.

- **Dobrar no próprio conjunto** e, em paralelo, **isolar o criativo numa CBO 1-1-1** com ~6 tickets/dia (até 8 se o criativo se destaca). Na pré-escala, ROI ≥1,5; abaixo de 1, morre (#160).
- **CBO de pré-escala** com 1–5 validados juntos, ~1,5–2 tickets/dia, para ver se "aguenta o tranco" (#140).
- **Campanha "melhores da semana"** (#178): os 5–7 validados da semana numa CBO 1-3-X (todos os anúncios em cada conjunto), "para se matarem entre eles", com ~0,75–1 ticket/dia. Roda em paralelo às campanhas de teste e escala +20–30%/dia.
- Equivalentes: campanha "Gol Bolinha" só com validados (CBO, 1 ad por conjunto ou todos juntos) (#168).

## 7. Escala: as ferramentas

Combine várias. Nenhum operador escala com uma só.

### 7.1 Vertical gradual
+20–30%/dia quando a tendência melhora; mantém se estável; reduz se piora, na proporção da piora (#178, #140). Mexa **no máximo 1 vez por dia** e anote a data da última alteração para comparar depois (#140).

**Truque de tendência em massa (#178):** anote o ROI da janela móvel de 7 dias no dia da otimização; no dia seguinte compare com a janela deslocada um dia. Isso diz se a campanha melhorou ou piorou no último dia sem abrir campanha por campanha (útil com ~120 campanhas ativas).

### 7.2 Day trade de orçamento pelo CPA
Acompanhe o CPA durante o dia: dentro da margem, sobe; saiu, desce. Ex.: CPA R$30 com margem de R$150 → põe mais dinheiro. Uma campanha foi de R$800 para R$6.500 assim (#160). Funciona melhor em CBO já validada e com volume de vendas que dê leitura intradiária.

### 7.3 Horário de subida e picos
- **Entre antes do pico.** Identifique o primeiro pico de vendas (ex.: 7h) e escale **1h–1h30 antes** (5h40–5h50), porque a Meta demora para redistribuir (#159 Davi). Mesmo racional do "subir às 2h" (#160).
- **Corte nos limbos.** Ex.: diabetes tinha "limbo" de 5h–9h sem conversão; cortar 70% do orçamento nesse horário e voltar às 9h (#145).
- **Campanhas programadas por horário** (manhã/tarde/noite) com orçamento fixo pelo CPA, depois de 15–20 dias de amostra mostrando as janelas de venda (#160). Ferramenta secundária.
- Com VSL, leia o horário da venda descontando a duração do vídeo: lucro às 22h veio de lead que entrou às 21h (#145).

### 7.4 Lateralização
"A escala é o volume" (#160). Três eixos:
- **Por criativo:** uma campanha por criativo vencedor, e variações (microleads, formatos, ganchos) para ter ~10 criativos por vencedor. 60 campanhas de R$500–1.000 somaram ~R$40 mil/dia (#159 Davi).
- **Por campanha:** mais campanhas com menos verba cada, em vez de poucas gigantes. Motivo: estabilidade; quando uma campanha concentrada tem dia ruim, o resultado inteiro cai (#178, ~120 campanhas ativas).
- **Por conta:** 10 criativos validados × 3 contas = 30 campanhas (#159). Cada conta com domínio, página e criativos próprios ("prédios" separados) dá escala e segurança (#160, #168).

### 7.5 Empilhamento
Campanha que aguentou orçamento → suba mais 2 campanhas iguais variando o orçamento inicial (500, 700…) para achar a "faixa de público" onde performa (#160). **Orçamento é variável de leilão**: teste começar em 100, 300, 500, 800, 1.200 (#160). Respeite um limite de campanhas por conta para não forçar demais.

### 7.6 Orçamento total (lifetime) encurtando prazo (#159 Kauê, tendência gringa)
- Em vez de 10 tickets/dia, ponha **10 tickets × 30 dias como orçamento total de 30 dias** (ticket R$37 → ~R$11,1 mil).
- Por quê: orçamento "alto" vence mais leilões, mas o gasto se dilui.
- **Para escalar, encurte o prazo** (30 → 20 dias), forçando mais gasto diário. Gastou todo o diário dentro da margem → aumente o orçamento. Acabou o prazo, renova.
- Toda a escala cabe em uma campanha por conta.
- Risco: bid ou orçamento configurado errado gasta tudo. Revise duas vezes.

### 7.7 Cost cap / bid cap
- **Cost cap (CPA desejado)** nas campanhas de maior orçamento: comece com uma meta folgada e vá "estressando"/baixando até o ponto em que gasta bem com ROI (#140). Escala melhor que bid cap, mas é menos preciso (pode gastar sem vender) (#168).
- **Bid cap (limite de lance):** a Meta só gasta se acredita entregar abaixo do lance. Ganha previsibilidade e CPA estável; dias sem gasto são normais (#145, #168). Variante: orçamento inflado e todo o controle via bid por conjunto, sem mexer em orçamento (#145).
- Divergência: um operador nunca passou de 6 dígitos/dia com bid cap (#168); outros têm nele a base da operação (#159, #145). Ver §8.

### 7.8 Escala "baiana" (alternativa)
- 1 campanha com **1-50-1, 1-100-1 ou 1-250-1**: 50–250 conjuntos com o mesmo criativo (ou até 10 vencedores), R$3–7 por conjunto, ou CBO de US$100–300 com 100 conjuntos (#160, #168).
- Avalie a campanha como um todo, não conjunto a conjunto. O volume de conjuntos acha mais fatias.
- Funcionou forte de nov/2025 a ~mai/2026 em nutra; depois "mudou um pouco" (#168). As campanhas não se sustentam muito tempo e exigem recriação (#160). É trabalho braçal.
- "Tem conta que performa só o baiano, tem conta que performa só o meu" (#160): rode como uma ferramenta a mais, não como religião.

### 7.9 Nunca mate a campanha vencedora
- **Desescala gradual:** campanha de R$30 mil/dia com ROI 2,2 caindo para 2 → 1,9 → 1,8: reduza na mesma frequência em que subia; dá para "sugar mais um pouco". Se ficar negativa, corte forte (#178).
- **Duas categorias:** a que nasceu ruim, mata e não volta. A que foi muito bem (R$5–10 mil/dia) e caiu, **deixe a R$30/dia**. Depois de ~1 mês, se gastou R$150 na semana e vendeu R$500 (ROI ~3), suba para R$100 e reescale. Uma campanha foi desescalada e reescalada 5–6 vezes (#178).
- Não pause criativos e leads antigos em escala: os que "não vendem" alimentam o remarketing dos que vendem (#175).

### 7.10 Não compita consigo mesmo no leilão
- Campanhas duplicadas do mesmo anúncio **competem no leilão** e derrubam o ROI, principalmente com margem de front apertada (#159 Davi). Por isso Davi lateraliza por criativo diferente, não por duplicata.
- O mesmo vale para clonar anúncio de concorrente: quem paga mais na mesma fatia "engole" o copiador (#160, #168). Modele estrutura, troque elementos.
- Quem escala por duplicação (baiana) aceita esse custo em troca de alcance; é escolha consciente, não acidente.

### 7.11 Multiplicador de orçamento (#159 Davi)
Subir de R$10 para R$100 (10×) muda o público alcançado e derruba o ROI. Se o criativo vai precisar de orçamento alto, **teste já com orçamento alto** (R$200–300/dia com ticket R$39) e corte com R$30–35 gastos sem resultado. Daí escale 300 → 1.000 → 2.000 → 4.000 → 8.000 (≈2× por passo). "Antecipo o prejuízo, mas o criativo bom já está jogando para ganhar."

### 7.12 Meta de investimento, não de faturamento
Foque no que você controla. Com ROI 2 e meta de R$100 mil/dia de faturamento, às 5h30 o orçamento do dia já precisa somar R$50–55 mil, mesmo apertando o ROI (#159 Davi). Resultado relatado: de R$10 mil para R$80–100 mil/dia com ROI caindo de ~2,5 para ~1,95, "nunca de 2 para 1,5". Volume dá estabilidade estatística: houve oferta que dava prejuízo abaixo de R$3 mil/dia e lucrava acima (#159).

**CPA tolerado depende do back-end.** Com upsell/webinar devolvendo R$3–5 mil por cliente na semana, dá para pagar CPA de R$300–500 num front de R$299 e ganhar mais leilões (#146, #140). "Só se preocupa com CPA baratinho quem não sabe fazer back-end." Calcule o CPA máximo pelo LTV de curto prazo (ver as referências de oferta/funil e de métricas), não pelo ticket do front.

### 7.13 Mentalidade ofensiva
Escale o que dá bom em vez de gastar energia analisando o que dá ruim (#168). Duas regras práticas: 1 dia ruim segura com lucro anterior; 2 dias ruins seguidos → investigue e reduza. Reduzir orçamento "é cair da montanha", depois demora a subir (#170). Para escalar com segurança, suba métricas (upsell, conversão) **antes** de a performance cair: "se bater 200 e cair, cai para 150; se cair com 100, cai para 50" (#175).

## 8. Divergências entre operadores e quando usar cada lado

| Tema | Posição A | Posição B | Quando usar |
|---|---|---|---|
| ABO vs CBO | ABO no teste, CBO na escala; maioria das contas performa assim (#160, #140) | Só CBO (#178); Advantage+ funciona em algumas contas (#139) | Conta nova: rode o teste de estrutura (§4.6). Sem dados: ABO para testar, CBO para escalar. |
| Ganchos por corpo na validação | 5 ganchos por corpo num conjunto barateia teste (#159 Kauê) | 1 ideia por anúncio; ganchos só depois do corpo validar, "um hook não salva um criativo" (#168, #178); máx. 2–3 (#171) | Low ticket com criativo barato: ganchos agrupados. VSL de ticket médio/alto e pós-Andromeda: corpos diferentes primeiro. |
| Day trade de orçamento | Funciona, ainda pós-Andromeda (#160) | Nunca funcionou no white, 1 ajuste/dia (#140) | Nutra/info gringa com volume e conta madura: day trade. Infoproduto white com expert: ajuste diário. |
| Bid/cost cap | Base da escala, CPA estável (#159, #145) | Nunca passou de 6 dígitos/dia (#168) | Margem apertada e necessidade de previsibilidade: bid cap. Quer volume máximo: CPA desejado ou orçamento aberto. |
| Escala baiana | Usa como ferramenta (#160, #168 em 2026) | Não duplicar, competem no leilão (#159 Davi) | Oferta com margem e criativo muito validado: baiana. Margem de front apertada: lateralize por criativo diferente. |
| Poucas vs muitas campanhas | Poucas campanhas com muita verba em poucas contas boas (#168) | Muitas campanhas menores (~120) por estabilidade (#178) | Operação com otimização 24h e contas muito boas: concentre. Operação enxuta: distribua o risco. |
| Ticket do teste | Menor ticket que faça sentido (#159 Davi) | 3 tickets em A/B (#139, #160); ticket do mercado (#159 Kauê) | Iniciante: menor ticket ou o do mercado. Com ferramenta de A/B no player/página: 2–3 tickets de saída. |
| Oferta que empata | Joga fora, "a que escala nasce boa" (#159 Kauê) | Otimiza ticket/upsell antes (#159 Davi, #160) | Se o topo do funil (CTR, retenção) está bom e só a margem falha: otimize back-end. Se tudo é medíocre: descarte. |
| Volume de criativos | 30–60/semana a 100–150/dia (#171, #177) | ~10/mês, cada um uma hipótese (#167) | Nutra/black gringa: volume. Infoproduto com expert e marca: menos, mais pensados. |

## 9. Worldwide por idioma

- **Hack consensual:** duplique as melhores campanhas com **segmentação por idioma** (ex.: português) e **mundo todo, excluindo o país principal**. Pega brasileiros no exterior, Portugal, Angola, Moçambique (#159, #140, #178, #176).
- Requisito: **checkout que processa pagamento internacional** e preço coerente (no global, dólar; checkout converte para moeda local e aprova mais) (#176).
- Comportamento: primeiros dias com ROI "absurdo", depois estabiliza abaixo. Escala menos que o país principal, mas é dinheiro na mesa. Caso: ROI 4 no dia seguinte, ~R$45 mil de lucro em 45 dias (#159).
- Exclua países com política de aprovação problemática para o seu nicho (um operador exclui Singapura, Taiwan, Indonésia) (#140).
- Para ofertas gringas, a mesma lógica vale para inglês, espanhol, francês, alemão (worldwide por idioma, excluindo alguns países) (#160, #176). Detalhes de mercado, tiers e meios de pagamento ficam na referência de internacionalização (`internacionalizacao.md`).

## 10. Aquecimento (Hammer ads) e remarketing

- **Hammer ads** (via Jeremy Haynes, #182): para quem agendou call ou se inscreveu no webinar, campanha de **alcance ou visualização de vídeo** com conteúdo: o produto por dentro, comunidade, resultados, **uma objeção por anúncio**. Frequência **15–20** entre o agendamento e a call. "Cada anúncio que ela vê economiza tempo da call."
- Diferencie-se dos concorrentes no aquecimento: depois que a pessoa mostra intenção, o feed dela enche de anúncios do mesmo tema; explicar só a sua solução não basta (#182).
- **Captação de webinar para público de engajamento** com anúncio estático de tom "convite único", diferente dos anúncios de VSL para não confundir (#182).
- **Não exclua público quente** (seguidores): no relato, engajamento e captação orgânica subiram, não caíram (#140).
- **Turbinar post para ganhar seguidor é desperdício**: o seguidor que chega por campanha de conversão já sabe que você vende e é mais qualificado (#146). Tráfego direto rende +100 mil seguidores/mês como efeito colateral (#178, #140).
- Remarketing explícito por janelas (15/30/45/60 dias) é citado como "segredo" de CPA baixíssimo no TikTok (#145); no Meta, o efeito vem de não pausar anúncios/leads antigos (§7.9). (Fundamento geral — não veio dos episódios: públicos personalizados de quem viu ≥50% da VSL ou iniciou checkout são o remarketing de maior intenção; mantenha frequência sob controle.)

## 11. Rastreamento e leitura de dados

- **Pixel + API de conversões** enviando Purchase com valor e moeda corretos. A CBO só distribui bem com "tracking certinho" (#140). (Fundamento geral: configure a CAPI pelo checkout/gateway com deduplicação por event_id; confira no Gerenciador de Eventos a qualidade de correspondência.)
- **Tracker independente** (RedTrack ou similar) para lucro real, gasto por hora e atribuição por campanha quando a plataforma demora a marcar (#168, #145, #170).
- **UTM por criativo** até o player: no VTurb, filtrar por `utm_content` mostra qual criativo gera mais retenção na VSL, "nem sempre o campeão" (#171). Acompanhe retenção por campanha, não pela média da conta (#145).
- **Histórico de alterações (o "reloginho") para engenharia reversa:** no melhor dia, veja que orçamento, horários e campanhas você mexeu e repita (#159 Davi).
- **Planilha de lucro diária e mensal** com imposto deduzido (taxa da Meta no Brasil ~12–13%) e conversão de moeda (#160, #145). Planilha com links diretos para a conta na data de hoje e formatação condicional por cor para bater o olho (#168, #171).
- **RPV (receita por visualização de página):** gastou R$1.000, 1.000 views, faturou R$5.000 → RPV R$5. Pagando R$2,50/view, ROI 2. Use para saber quanto CPC você aguenta e quanto a VSL precisa converter (#178, #140).
- Métricas de criativo e mapa métrica → alavanca (CPM alto → formato; CTR baixo → CTA; hook rate baixo → gancho; hold rate baixo → edição) estão na referência de criativos (`criativos.md`) (#171).

## 12. Contas, redundância e rejeições

Redundância de contas é gestão de risco operacional, não truque. Faça do jeito legítimo:

- **Várias contas e BMs legítimas, com ativos próprios** (domínio, página, pixel) e pagamento regular. Se uma cai, a operação continua (#168, #160). Isole: estrutura "mãe com várias filhas" ligada a tudo tende a cair em cascata.
- **Conta com histórico vale ouro.** Aqueça contas novas com gasto crescente e conteúdo comum antes de jogar verba alta (#168, #145).
- **Expert com Instagram real e ativo** deixa as contas fortes; operação white que nunca tomou bloqueio (#140). Ao mesmo tempo, perder o Instagram não é fatal: uma operação escalou 30 dias com página nova de 10 seguidores (#178, #175).
- **Rejeição:** descarte o criativo reprovado e siga; só insista ajustando a copy se for variação de um vencedor (#159). Não "enxugue gelo" subindo e derrubando conta: entenda a causa, leia a política citada, corrija copy e página (#168). Promessas de saúde e renda são o motivo nº 1: siga as regras de compliance da referência de copy (`copy.md`) (sem garantia de ganho, sem cura, sem antes/depois enganoso).
- **Anos eleitorais** tornam a Meta mais rígida e instável (2018, 2024, 2026) (#160, #170, #145). Tenha outra fonte de tráfego pronta (ver `google-youtube.md` e `tiktok-native.md`).
- **O que a skill não orienta:** cloaker, "cloaker de áudio", ocultar anúncio via catálogo para fugir da revisão, antidetect/proxy/fingerprint para burlar banimento, compra de contas de terceiros. Isso viola as políticas da Meta e põe conta e caixa em risco; a alternativa é copy compliant, várias contas legítimas, domínios próprios e diversificação de fontes.

## 13. Erros comuns

- Testar em **uma conta só** e concluir que a oferta é ruim (#159, #170).
- Copiar a estrutura que "fulano falou" sem testar na própria conta (#139).
- Validar só o front e deixar o upsell para depois (#178).
- Baixar verba nas primeiras horas de uma campanha de VSL porque "ainda não vendeu" (#168).
- Escalar dobrando orçamento e duplicando conjunto de forma brusca (derrubou uma conta em 6 horas no TikTok; no Meta, derruba ROI) (#145, #159).
- Matar campanha que já foi vencedora em vez de desescalar (#178).
- Otimizar métrica secundária (hook rate, CTR) em criativo que vende; ou culpar a VSL quando o problema é criativo clickbait (CPC R$0,30 e retenção de 25% no 1º minuto) (#178, #143).
- Reescrever a VSL antes de testar criativos suficientes (≥15; alguns só desistem depois de 50) (#171, #177).
- Relaxar no auge da escala: "o perpétuo é uma esteira" (#178).
- Configurar errado orçamento total ou bid e gastar tudo (#159).
- Gestor defensivo: pouco orçamento, medo de subir com CPA bom (#168, #145).

## 14. Playbook: semana 1 de uma oferta nova

Pressupõe funil completo (criativo → página/VSL → checkout → upsell) e 10–15 criativos de ideias diferentes prontos.

**Dia 0 (preparação)**
- Rode o checklist de §3: ticket, 2 contas, sem bump, tracking testado com compra real, connect rate ok.
- Nomeie tudo com padrão simples (data + AD numerado + estrutura).
- Defina antes: ticket, CPA máximo (pelo LTV de curto prazo), régua de corte e orçamento total da semana.
- Escolha o dia de subida pelo nicho (fim de semana para low ticket BR; segunda/terça para renda extra; teste se não souber).

**Dia 1**
- Suba a 1ª leva (7–10 criativos) na estrutura escolhida (ex.: CBO 1-3-1 a ½ ticket ou ABO 1-3-1 a ~2× ticket), madrugada para pegar o dia inteiro.
- Não decida nada. Leia CPM, CPC, CTR, play rate e retenção da VSL por criativo. Anote o que destoa.

**Dia 2**
- Aplique a régua: sem venda com ~1 ticket gasto → corta (salvo initiate checkout muito bom). 2+ vendas → candidata a pré-escala.
- Suba o resto da leva. Peça ao copy variações do que tem sinal.

**Dia 3**
- ROI ≥1,5–2 → pré-escala (dobrar + isolar em CBO 1-1-1 ou "melhores da semana").
- Se nenhum criativo tem venda: confira funil antes do tráfego (retenção do 1º minuto, pitch, checkout). Se o topo está ruim, o problema é criativo/lead; se chegam ao pitch e não compram, é oferta.

**Dias 4–5**
- Escala vertical +20–30%/dia nos sobreviventes; 1 mexida por dia.
- Nova leva de criativos: ~60–70% variações do que validou (outros formatos, mesma copy), ~30–40% ideias novas.
- Se já tem 2–3 vencedores: lateralize para a 2ª conta e duplique por idioma (worldwide) se o checkout permitir.

**Dias 6–7**
- Revisão da semana: quantos criativos testados, % que vendeu, CPA médio, ROI front e front+upsell, gargalo principal.
- Decisão: **escala** (ROI estável ≥ meta, vários vencedores), **otimiza** (topo bom, margem fraca → upsell/ticket/lead), **ou descarta** (15+ criativos decentes sem validar e métricas de VSL ruins → refaça VSL ou mude oferta).

## 15. Como auditar uma conta/campanha

**O que pedir ao usuário**
1. Ticket do front, upsells e ticket médio real; CPA máximo que ele aceita e por quê.
2. Print/export do gerenciador (7 e 30 dias) por campanha, conjunto e anúncio: gasto, compras, CPA, ROAS, CPM, CTR, CPC, hook rate.
3. Estrutura atual (ABO/CBO/Advantage+, nº de campanhas e contas, orçamento, bid).
4. Métricas da VSL/página: play rate, retenção 1º minuto, retenção no pitch, conversão da VSL, conversão do checkout, % cartão vs Pix.
5. Histórico de alterações dos últimos 14 dias e o melhor dia do mês.
6. Quantos criativos foram testados no mês e quantos validaram.
7. Setup de tracking (pixel, CAPI, tracker externo, UTMs).

**O que olhar, em ordem**
1. **Tracking confiável?** Compras do gerenciador batem com o checkout (±10–20%)? Se não, nenhuma conclusão vale.
2. **Matemática:** CPA atual vs CPA máximo pelo LTV. ROI front e front+upsell vs benchmarks do nicho (ex.: info BR com expert ROI front 1,6–1,7 e front+upsell 2–2,4 (#140, #178)).
3. **Onde o funil quebra:** CPM/CTR (criativo/formato) → connect rate e play rate (técnico) → retenção 1º minuto (lead) → retenção no pitch (corpo) → conversão no pitch (oferta) → checkout → upsell.
4. **Volume e diversidade de criativo:** poucos criativos ativos, todos parecidos, ou vencedor único sustentando tudo = risco.
5. **Estrutura e manejo:** saltos bruscos de orçamento, duplicatas competindo, campanhas vencedoras pausadas, campanhas de teste nunca cortadas, uma conta só.
6. **Horários e dias:** gasto concentrado fora dos picos de venda; limbos sem corte.
7. **Contas:** reprovações recorrentes e motivo (copy de saúde/renda fora das regras?), dependência de uma única conta/BM.

**Formato da resposta da auditoria**
- Diagnóstico em 3–5 linhas com o gargalo principal e a evidência numérica.
- Ações em ordem de impacto/esforço, cada uma com a métrica que deve mexer e o prazo para reavaliar.
- O que **não** mexer (o que está verde).
