#!/usr/bin/env python3
"""Calculadora de unit economics para funil de produto digital.

Responde as perguntas que decidem se uma oferta escala:
  - Quanto entra de verdade por comprador (front + bump + upsells + backend, menos taxas/imposto/reembolso)?
  - Qual o CPA de break-even e o CPA máximo para a margem que eu quero?
  - Qual ROAS/ROI (sobre o faturamento BRUTO do front, que é o que o gerenciador mostra) empata?
  - Com o CPA atual, quanto sobra por dia em cada nível de investimento?

Exemplos:
  python calc_funil.py --ticket 297 --upsell 597:0.25 --upsell 997:0.10 --taxa-plataforma 0.07 --imposto 0.06 --reembolso 0.05
  python calc_funil.py --ticket 27 --bump 17:0.30 --upsell 67:0.15 --cpa 22 --invest 1000,5000,20000
  python calc_funil.py --ticket 37 --moeda US$ --cambio 5.4 --margem-alvo 0.30 --json
"""
import argparse
import json
import sys


def parse_offer(text):
    """'preco:taxa' -> (preco, taxa). Taxa em fração (0.25) ou % (25)."""
    try:
        price, rate = text.split(":")
        price, rate = float(price), float(rate)
    except ValueError:
        raise argparse.ArgumentTypeError(f"use preco:taxa_de_conversao, ex. 597:0.25 (recebi '{text}')")
    if rate > 1:
        rate /= 100
    return price, rate


def frac(value):
    v = float(value)
    return v / 100 if v > 1 else v


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--ticket", type=float, required=True, help="preço do front (o que o comprador paga)")
    p.add_argument("--bump", type=parse_offer, action="append", default=[], help="order bump preco:taxa (repetível)")
    p.add_argument("--upsell", type=parse_offer, action="append", default=[],
                   help="upsell/downsell preco:taxa sobre compradores do front (repetível)")
    p.add_argument("--backend", type=float, default=0.0,
                   help="receita bruta média extra por comprador vinda de backend (webinar, recorrência, high ticket) no horizonte que você aceita esperar")
    p.add_argument("--taxa-plataforma", type=frac, default=0.0, help="taxa da plataforma/gateway sobre o faturamento (ex. 0.07)")
    p.add_argument("--imposto", type=frac, default=0.0, help="imposto sobre o faturamento (ex. 0.06)")
    p.add_argument("--reembolso", type=frac, default=0.0, help="taxa de reembolso+chargeback sobre o faturamento (ex. 0.05)")
    p.add_argument("--custo-variavel", type=float, default=0.0, help="custo fixo por venda (entrega, app, comissão de afiliado/coprodutor em valor)")
    p.add_argument("--comissao", type=frac, default=0.0, help="comissão percentual (coprodução/afiliado) sobre o líquido")
    p.add_argument("--margem-alvo", type=frac, default=0.30, help="margem de lucro desejada sobre a receita líquida (padrão 0.30)")
    p.add_argument("--cpa", type=float, help="CPA atual observado (para projetar lucro)")
    p.add_argument("--invest", type=str, help="níveis de investimento diário para projetar, ex. 1000,5000,20000")
    p.add_argument("--moeda", default="R$", help="símbolo da moeda dos preços (padrão R$)")
    p.add_argument("--cambio", type=float, default=1.0, help="multiplicador para converter a moeda dos preços na moeda do gasto de anúncio")
    p.add_argument("--json", action="store_true", help="saída em JSON")
    a = p.parse_args()

    fx = a.cambio
    gross_front = a.ticket * fx
    gross_bump = sum(pr * r for pr, r in a.bump) * fx
    gross_ups = sum(pr * r for pr, r in a.upsell) * fx
    gross_back = a.backend * fx
    gross_total = gross_front + gross_bump + gross_ups + gross_back

    deductions = a.taxa_plataforma + a.imposto + a.reembolso
    net = gross_total * (1 - deductions)
    net = net * (1 - a.comissao) - a.custo_variavel * fx
    net_front_only = gross_front * (1 - deductions) * (1 - a.comissao) - a.custo_variavel * fx

    cpa_be = net                                  # CPA que zera o lucro
    cpa_max = net * (1 - a.margem_alvo)           # CPA para manter a margem-alvo
    roas_be = gross_front / cpa_be if cpa_be > 0 else float("inf")      # ROAS no gerenciador (fat. bruto do front / gasto)
    roas_alvo = gross_front / cpa_max if cpa_max > 0 else float("inf")
    roi_be_total = gross_total / cpa_be if cpa_be > 0 else float("inf")  # ROI considerando ticket médio total
    ticket_medio = gross_front + gross_bump + gross_ups

    out = {
        "moeda_gasto": a.moeda if fx == 1 else "moeda do gasto (após câmbio)",
        "receita_bruta_por_comprador": {
            "front": round(gross_front, 2), "bump": round(gross_bump, 2), "upsells": round(gross_ups, 2),
            "backend": round(gross_back, 2), "total": round(gross_total, 2),
            "ticket_medio_imediato": round(ticket_medio, 2),
        },
        "receita_liquida_por_comprador": round(net, 2),
        "receita_liquida_so_front": round(net_front_only, 2),
        "cpa_break_even": round(cpa_be, 2),
        "cpa_break_even_so_front": round(net_front_only, 2),
        f"cpa_max_margem_{int(a.margem_alvo*100)}pct": round(cpa_max, 2),
        "roas_break_even_no_gerenciador": round(roas_be, 2),
        "roas_alvo_no_gerenciador": round(roas_alvo, 2),
        "roi_break_even_sobre_ticket_medio_total": round(roi_be_total, 2),
    }

    if a.cpa:
        cpa = a.cpa
        lucro_venda = net - cpa
        out["com_cpa_atual"] = {
            "cpa": cpa,
            "lucro_por_venda": round(lucro_venda, 2),
            "margem_sobre_liquido": round(lucro_venda / net, 3) if net else None,
            "roas_no_gerenciador": round(gross_front / cpa, 2),
            "roi_ticket_medio_total": round(gross_total / cpa, 2),
            "status": "lucro" if lucro_venda > 0 else ("empate" if abs(lucro_venda) < 0.01 else "prejuízo"),
        }
        if a.invest:
            proj = []
            for level in [float(x) for x in a.invest.split(",") if x.strip()]:
                vendas = level / cpa
                proj.append({"invest_dia": level, "vendas_dia": round(vendas, 1),
                             "fat_bruto_dia": round(vendas * gross_total, 2),
                             "lucro_dia": round(vendas * lucro_venda, 2),
                             "lucro_mes_30d": round(vendas * lucro_venda * 30, 2)})
            out["projecao_cpa_constante"] = proj
            out["aviso_projecao"] = "CPA costuma subir quando o investimento sobe; trate a projeção como teto otimista."

    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return

    m = "" if fx != 1 else a.moeda + " "
    r = out["receita_bruta_por_comprador"]
    print("== Unit economics por comprador ==")
    print(f"Bruto: front {m}{r['front']:.2f} | bump {m}{r['bump']:.2f} | upsells {m}{r['upsells']:.2f} | backend {m}{r['backend']:.2f} | total {m}{r['total']:.2f}")
    print(f"Ticket médio imediato (front+bump+upsells): {m}{r['ticket_medio_imediato']:.2f}")
    print(f"Líquido por comprador (após taxas, imposto, reembolso, comissão, custo): {m}{out['receita_liquida_por_comprador']:.2f}")
    print()
    print("== Quanto posso pagar por venda ==")
    print(f"CPA break-even (funil todo): {m}{out['cpa_break_even']:.2f}   | só front: {m}{out['cpa_break_even_so_front']:.2f}")
    print(f"CPA máximo p/ margem {int(a.margem_alvo*100)}%: {m}{cpa_max:.2f}")
    print(f"ROAS de empate no gerenciador (fat. front / gasto): {out['roas_break_even_no_gerenciador']:.2f}  | ROAS alvo: {out['roas_alvo_no_gerenciador']:.2f}")
    if a.cpa:
        c = out["com_cpa_atual"]
        print()
        print(f"== Com CPA atual {m}{c['cpa']:.2f} ==")
        print(f"Lucro por venda: {m}{c['lucro_por_venda']:.2f} ({c['status']}) | ROAS gerenciador {c['roas_no_gerenciador']:.2f} | ROI ticket médio {c['roi_ticket_medio_total']:.2f}")
        for row in out.get("projecao_cpa_constante", []):
            print(f"  invest {m}{row['invest_dia']:,.0f}/dia -> {row['vendas_dia']} vendas, lucro {m}{row['lucro_dia']:,.2f}/dia (~{m}{row['lucro_mes_30d']:,.0f}/mês)")
        if "aviso_projecao" in out:
            print("  " + out["aviso_projecao"])


if __name__ == "__main__":
    sys.exit(main())
