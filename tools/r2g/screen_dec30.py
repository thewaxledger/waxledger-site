"""Rank the Dec 30 overnight sweep (localStorage wlSearchDec30 + wlPopDec30 from the pane, saved as
screen-2026-12-30-search.json / -pop.json) for raw-to-gem headroom.

For each spec with 10+ PSA 10 sales in 90 days: with the pop's gem rate (assumed 35% when no pop yet) compute the
highest raw price at which the model still clears (expected value > 0) and the raw at a 10-point margin. Specs already
on the board (specs on the board, by id) are dropped. Output: a ranked list to feed the eBay raw reads.
Usage: python3 screen_dec30.py [--all]   (prints the table; --all includes specs under 10 sales)
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
A = dict(fee=39.99, feeHigh=59.99, feeCap=500, ship=10, sellFee=.13, haircut=.20, missReal=.85, assumedGem=.35)

def fee(p10): return A["feeHigh"] if p10 > A["feeCap"] else A["fee"]
def raw_max(p10, p9, gem):
    net10 = p10 * (1 - A["haircut"]) * (1 - A["sellFee"]); netMiss = (p9 or 0) * A["missReal"] * (1 - A["sellFee"])
    ev = gem * net10 + (1 - gem) * netMiss
    return ev - fee(p10) - A["ship"], net10, netMiss
def breakeven_gem(p10, p9, raw):
    net10 = p10 * (1 - A["haircut"]) * (1 - A["sellFee"]); netMiss = (p9 or 0) * A["missReal"] * (1 - A["sellFee"])
    allIn = raw + fee(p10) + A["ship"]
    return (allIn - netMiss) / (net10 - netMiss) if net10 != netMiss else None

def load(name):
    p = os.path.join(HERE, name)
    return json.load(open(p)) if os.path.exists(p) else {}

def main():
    search = load("screen-2026-12-30-search.json"); pop = load("screen-2026-12-30-pop.json")
    board = set(json.load(open(os.path.join(HERE, "board-specs.json")))) if os.path.exists(os.path.join(HERE, "board-specs.json")) else set()
    rows = {}
    for term, r in search.items():
        for h in r.get("hits", []):
            if h.get("err") or not h.get("avg10"): continue
            if h["spec"] in board: continue
            rows[h["spec"]] = h
    out = []
    for spec, h in rows.items():
        n10 = h["n10"]
        if n10 < 10 and "--all" not in sys.argv: continue
        p = pop.get(spec) or {}
        gem = (p["pop10"] / p["popTotal"]) if p.get("popTotal") else None
        g = gem if gem is not None else A["assumedGem"]
        rmax, net10, netMiss = raw_max(h["avg10"], h.get("avg9"), g)
        out.append(dict(spec=spec, desc=h["desc"], n10=n10, avg10=h["avg10"], avg9=h.get("avg9"), n9=h.get("n9"), gem=gem, pop=p.get("popTotal"), rawMax=rmax, net10=net10))
    out.sort(key=lambda x: -x["rawMax"])
    print(f"{'spec':>9} {'n10':>4} {'avg10':>8} {'avg9':>7} {'gem':>5} {'pop':>6} {'rawMax':>8}  desc")
    for x in out:
        print(f"{x['spec']:>9} {x['n10']:>4} {x['avg10']:>8.0f} {(x['avg9'] or 0):>7.0f} {('%.0f%%' % (x['gem']*100)) if x['gem'] is not None else '  ?':>5} {(x['pop'] or 0):>6} {x['rawMax']:>8.0f}  {x['desc']}")
    print(len(out), "specs")
    json.dump(out, open(os.path.join(HERE, "screen-2026-12-30-ranked.json"), "w"), indent=0)

if __name__ == "__main__": main()
