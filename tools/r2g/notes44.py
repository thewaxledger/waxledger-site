"""Notes for the psa-44.json batch (Dec 7): five cards from the Dec 7 wide search (tools/r2g/dec7-findings.md) added to
the board. psa-44.json holds all 20 lite pulls the search made (newest 30 PSA 10 / 10 PSA 9 medians instead of 50 / 25,
because PSA's sales endpoint allows about 80 page calls per 20-minute window) with eBay sold raw medians from the same
morning (last 45 days, graded and parallel titles excluded); the other 15 are ready for the board when their notes are
written: Rodgers 2005 Topps #431 (Grade, +$26 on 93 sales), Judge 2017 Topps Chrome #169 Refractor (Grade, +$139, raw on
6 sales), Ohtani 2018 Big League #141 (Grade, +$52), Ohtani 2018 Stadium Club #138 (Grade, +$20), Ohtani 2018 Finest #100,
Gallery #116 and Opening Day #200 (Marginal), Castle 2024-25 Prizm #234 Silver (Marginal), Rivera 1992 Bowman #302
(Marginal; 23% of the pop is an 8), Mendoza 2026 Topps #301 (Thin, 20 sales; spec to verify as the base card), Brady 2000
Bowman Chrome #236 (Grade on paper, +$4,248 a card on a $2,870 stake, raw on 8 sales: Aidan's call), LeBron and Curry
2025-26 Topps Chrome X-Fractors and Basketball Refractors (raw not read). Cards whose eights are 9% or more of the pop
carry the stress line from notes29.py. Usage: python3 notes44.py"""
import json, os
from r2gnotes import write_notes, money, signed, pct, A
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "psa-44.json")))
LEAD = {
 "ohtani-2018-heritage-600": "Heritage paper rookie, base (#600), the 1969-design card from his rookie year; the Topps #700, Update US1 and US285, Bowman #49 and Chrome Update HMT1 are on the board. The most-sold Ohtani card at PSA this quarter after the Topps Chrome #150 and Update cards.",
 "ohtani-2018-allen-ginter-100": "Allen & Ginter paper rookie, base (#100). The highest gem rate of any Ohtani rookie on the board (80%), which is the whole case: the 10 is only $330.",
 "peyton-1998-bc-1": "Bowman Chrome rookie, base (#1), the first-year Chrome card; his 1998 Topps Chrome #165 is on the board. First Peyton Manning Bowman card on the board.",
 "peyton-1998-finest-121": "Finest rookie, base (#121), the cheaper 1998 Chrome-stock Manning rookie.",
 "flagg-2025-tc-sapphire": "Topps Chrome Sapphire Edition, base (#251), the Sapphire version of the Topps Chrome rookie whose base, Refractor, X-Fractor, Prism, Pulsar and Basketball Refractor are on the board. A $650 raw card, so the stake is the risk: the raw median is seven eBay sales in 45 days.",
}
TAIL = {
 "ohtani-2018-heritage-600": "The 10 has run $15 to $850 inside the window (the $15 is a mis-listed sale), $500 the latest; 5% of the pop is an 8. Buy centred copies at $130 or under; the margin is the 52% gem rate against a 32% break-even, not the price.",
 "ohtani-2018-allen-ginter-100": "The margin is thin in dollars (+$25 a card) and wide in gem rate (80% against 59%), so it survives a $50 drop in the 10 but not a $160 raw price. A $130 card that is almost always a 10: the trade works on volume, not on any one card.",
 "peyton-1998-bc-1": "A 20% gem rate, but the 10 is $990 against a $145 all-in, so a 9 ($182) nearly covers the cost and the break-even gem rate is 2%. The risk is the grade distribution, not the price: 10% of the pop is an 8 and a 1998 Chrome card has print lines and chipping, so buy only copies that show clean under a loupe and pay the $59.99 Standard fee for the $500-plus declared value. 30 PSA 10 sales in 90 days, just over the floor.",
 "peyton-1998-finest-121": "A $310 ten on a 52% gem rate against a 19% break-even, with 9% of the pop at 8 or lower. The Finest has a protective coating that collectors peel; graded copies with the coating on grade better, so buy with it intact.",
 "flagg-2025-tc-sapphire": "The biggest expected value on the board in dollars (+$528 a card) and the biggest stake ($720 all-in at the $59.99 Standard fee). 38 PSA 10 sales in 90 days at a $2,715 median, $2,500 the latest, the 9 $755; 52% gem with 7% at 8 or lower. The raw price is seven sales, so treat $650 as a guide and buy on a current comp. Pulled Dec 7 on the lite method (newest 30 PSA 10 sales, 10 PSA 9).",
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
    head = "Thin market, passes on value" if d["n10"] < A["minSales"] else "Grades"
    txt = f"{head}: a {money(p10)} PSA 10 nets about {money(net10 - allIn)} over the {money(allIn)} all-in, {nine}, and {pct(gem)} gem against {bet} gives {signed(ev)} expected value."
    low = (d["popTotal"] - d["pop10"] - d["pop9"]) / d["popTotal"]
    if low >= 0.09:
        stress = gem * net10 + (d["pop9"] / d["popTotal"]) * netMiss + low * 0.4 * netMiss - allIn
        txt += f" {pct(low)} of the PSA pop is an 8 or lower and the model prices every miss as a 9; with those valued at 40% of a 9 the expected value is {signed(stress)}."
    CLOSE[key] = txt + " " + TAIL[key]
if __name__ == "__main__":
    write_notes("psa-44.json", LEAD, CLOSE, "Dec 7")
