"""Notes for the two football cards added Dec 13 at Aidan's request (football / basketball search), from psa-48.json:
Fernando Mendoza 2026 Topps Flagship #301 (spec 17205351; full pull Dec 13: all 25 PSA 10 and 7 PSA 9 sales in 90 days,
pop report; raw from 162 eBay base sales Dec 9 to 13; the eBay graded search read the same day shows 25 base PSA 10
sales at a $430 median, so the spec's sales are the base card and not a foil parallel) and Ashton Jeanty 2025 Panini
Prizm #315 Silver (spec 15125104; lite pull: newest 30 PSA 10 / 10 PSA 9; raw from 58 eBay sales in 45 days).
Mendoza first went on earlier the same day as Thin market from the Dec 7 lite pull (20 sales); with 25 sales it is Grade.
Screened Dec 13 and left off: see dec13-screen.json (Mendoza Topps Now FMEN fails on an $83 median; Sanders, Skattebo,
Shough, Milton and Odunze Silvers; no other 2026 Flagship or Chrome Football rookie and no 2026-27 Flagship Basketball
rookie has more than 4 PSA 10 sales yet). Both cards go on with an add-only append. Usage: python3 notes48.py"""
import json, os
from r2gnotes import write_notes, money, signed, pct, A
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "psa-48.json")))
LEAD = {
 "mendoza-2026-topps-301": "Topps Flagship base rookie (#301) of the first pick in the 2026 draft: a $2.50 raw card whose PSA 10s sell at a $400 median, on 25 sales and a PSA pop of 175.",
 "jeanty-2025-prizm-315-silver": "Prizm Silver rookie (#315) of the Raiders running back: a $9.50 raw card with a $180 PSA 10 on 18 sales and a 54% gem rate.",
}
TAIL = {
 "mendoza-2026-topps-301": "The whole trade is the early-pop premium: 77 PSA 10s exist and 25 sold in 90 days between $200 and $768 (latest $450 on Dec 10), while the raw card sold 162 times in five days at a $2.50 median. Raw cost is nothing, so the stake is the $50 grading and shipping, and a $66 nine gets nearly all of it back. The PSA 10 price will fall as the pop grows, and a base flagship card can be graded by the thousand: at a $150 ten the expected value is still about +$21 at this gem rate, at $100 about +$5, under about $82 it is a loss. Send centred copies now at the Value tier and sell on return; do not hold.",
 "jeanty-2025-prizm-315-silver": "Thin on volume, not on price: 18 PSA 10 sales in 90 days from $89 to $300, the latest at $149 on Dec 3, below the median; at $149 the expected value is about +$12. More than half the graded copies gem, which is what carries it: a miss at a $45 nine loses about $26. Raw Silvers sold 58 times in 45 days at a $9.50 median; buy under $12 and check centring, the usual Prizm fault.",
}
CLOSE = {}
for key in LEAD:
    d = D[key]
    p10, p9, raw = d["med10"], d["med9"], d["rawMed"]
    gem = d["pop10"] / d["popTotal"]; fee = A["feeHigh"] if p10 > A["feeCap"] else A["fee"]
    allIn = raw + fee + A["ship"]; net10 = p10 * (1 - A["haircut"]) * (1 - A["sellFee"]); netMiss = p9 * A["missReal"] * (1 - A["sellFee"])
    ev = gem * net10 + (1 - gem) * netMiss - allIn; be = (allIn - netMiss) / (net10 - netMiss)
    nine = f"a {money(p9)} nine " + (f"clears it by about {money(netMiss - allIn)}" if netMiss >= allIn else f"loses about {money(allIn - netMiss)}")
    head = "Thin market, passes on value" if d["n10"] < A["minSales"] else ("Marginal" if gem - be < A["minMargin"] else "Grades")
    txt = f"{head}: a {money(p10)} PSA 10 nets about {money(net10 - allIn)} over the {money(allIn)} all-in, {nine}, and {pct(gem)} gem against a {pct(be)} break-even gives {signed(ev)} expected value."
    low = (d["popTotal"] - d["pop10"] - d["pop9"]) / d["popTotal"]
    if low >= 0.09:
        stress = gem * net10 + (d["pop9"] / d["popTotal"]) * netMiss + low * 0.4 * netMiss - allIn
        txt += f" {pct(low)} of the PSA pop is an 8 or lower and the model prices every miss as a 9; with those valued at 40% of a 9 the expected value is {signed(stress)}."
    CLOSE[key] = txt + " " + TAIL[key]
if __name__ == "__main__":
    write_notes("psa-48.json", LEAD, CLOSE, "Dec 13")
