"""Notes for four more cards from the Dec 7 lite pulls in psa-44.json (added Dec 9): Ohtani 2018 Topps Gallery #116 and
Finest #100, Castle 2024-25 Prizm #234 Silver, Rivera 1992 Bowman #302. Each has 25+ PSA 10 sales in 90 days and all
four are Marginal on the model (gem rate within 10 points of break-even); they go on the board as Marginal so the
numbers are in front of members. The pulls are the lite method (newest 30 PSA 10 / 10 PSA 9 medians) with eBay sold raw
from Dec 7. Still in psa-44.json and not on the board: Mendoza 2026 Topps #301 (Thin, spec to verify), Brady 2000 Bowman
Chrome #236 (Aidan's call: a $2,870 stake), LeBron and Curry 2025-26 Topps Chrome X-Fractors and Basketball Refractors
(raw not read). Usage: python3 notes46.py"""
import json, os
from r2gnotes import write_notes, money, signed, pct, A
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "psa-44.json")))
LEAD = {
 "ohtani-2018-gallery-116": "Topps Gallery paper rookie, base (#116), the art-card rookie from his first year, 94 PSA 10 sales in 90 days and a 69% gem rate, the highest of his paper rookies on the board.",
 "ohtani-2018-finest-100": "Finest rookie, base (#100), the chromium rookie below Topps Chrome and Bowman Chrome in price: a $600 PSA 10 on 41 sales and a $206 raw card.",
 "castle-2024-prizm-234-silver": "Prizm rookie, Silver Prizm (#234), the 2024-25 Rookie of the Year's main chase parallel: a $593 PSA 10 on 28 sales, right over the volume floor, from a $45 raw card.",
 "rivera-1992-bowman-302": "Bowman rookie, base (#302), the Hall of Fame closer's one rookie card: 27 PSA 10 sales in 90 days at a $728 median from a $58 raw card, on a 15% gem rate.",
}
TAIL = {
 "ohtani-2018-gallery-116": "The gem rate is the card's strength and the price is its weakness: a $277 ten nets about $38 over the $155 all-in and the $110 nine loses $74, so 69% gem against a 66% break-even is +$3 a card. The latest 10 sold for $405, the high end of the window; the trade works at $350-plus and not at the median. Grade copies you already own, do not buy raw to grade.",
 "ohtani-2018-finest-100": "The $59.99 Standard fee applies above a $500 ten. A $599 ten nets about $141 over the $276 all-in and the $165 nine loses $154; 61% gem against a 52% break-even is +$24 a card on paper, but the latest 10 sold at $460, where the expected value is about –$34. The PSA 10 ran $460 to $1,290 in the window, so this is a sell-into-strength card: send sharp copies when the 10 is above $550, and not at $460.",
 "castle-2024-prizm-234-silver": "A $593 ten nets about $298 over the $115 all-in (the $59.99 fee above $500), but the $69 nine loses $64 and only 23% of the pop gems against an 18% break-even, so the expected value is +$19 on a $115 stake with three misses for every hit; 21% of the pop is an 8 or lower. The 28 PSA 10 sales are three over the floor and the latest sold at $500; a quiet week makes this a thin market. Buy centred copies only: Silvers chip and the pop says most do not gem.",
 "rivera-1992-bowman-302": "A $728 ten nets about $379 over the $128 all-in (the $59.99 fee above $500) and the $125 nine loses $35, so 15% gem against a 9% break-even is +$26 a card; but 38% of the PSA pop is an 8 or lower (eights alone are 23%) and the model prices every miss as a 9, so with those at 40% of a 9 the expected value is about +$5. A 1992 card with soft corners and print lines; six of seven copies miss, and the one that gems pays for them. The latest 10 sold at $725, level with the median.",
}
CLOSE = {}
for key in LEAD:
    d = D[key]
    p10, p9, raw = d["med10"], d["med9"], d["rawMed"]
    gem = d["pop10"] / d["popTotal"]; fee = A["feeHigh"] if p10 > A["feeCap"] else A["fee"]
    allIn = raw + fee + A["ship"]; net10 = p10 * (1 - A["haircut"]) * (1 - A["sellFee"]); netMiss = p9 * A["missReal"] * (1 - A["sellFee"])
    ev = gem * net10 + (1 - gem) * netMiss - allIn; be = (allIn - netMiss) / (net10 - netMiss)
    nine = f"a {money(p9)} nine " + (f"clears it by about {money(netMiss - allIn)}" if netMiss >= allIn else f"loses about {money(allIn - netMiss)}")
    bet = "a break-even near 0%" if be <= 0.005 else f"a {pct(be)} break-even"
    head = "Thin market, passes on value" if d["n10"] < A["minSales"] else ("Marginal" if gem - be < A["minMargin"] else "Grades")
    txt = f"{head}: a {money(p10)} PSA 10 nets about {money(net10 - allIn)} over the {money(allIn)} all-in, {nine}, and {pct(gem)} gem against {bet} gives {signed(ev)} expected value."
    low = (d["popTotal"] - d["pop10"] - d["pop9"]) / d["popTotal"]
    if low >= 0.09:
        stress = gem * net10 + (d["pop9"] / d["popTotal"]) * netMiss + low * 0.4 * netMiss - allIn
        txt += f" {pct(low)} of the PSA pop is an 8 or lower and the model prices every miss as a 9; with those valued at 40% of a 9 the expected value is {signed(stress)}."
    CLOSE[key] = txt + " " + TAIL[key]
if __name__ == "__main__":
    write_notes("psa-44.json", LEAD, CLOSE, "Dec 7")
