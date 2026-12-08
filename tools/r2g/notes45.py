"""Notes for five more cards from the Dec 7 lite pulls in psa-44.json (added Dec 8): Rodgers 2005 Topps #431, Judge 2017
Topps Chrome #169 Refractor, Ohtani 2018 Big League #141, Stadium Club #138 and Opening Day #200. Each has 25+ PSA 10
sales in 90 days; the pulls are the lite method (newest 30 PSA 10 / 10 PSA 9 medians) with eBay sold raw from Dec 7
(the Rodgers and Opening Day raw reads were repeated in the Dec 7 evening eBay loop: $20 on 73 and $60 on 109, the same
medians). Still in psa-44.json and not on the board: Ohtani Finest #100 and Gallery #116 (Marginal), Castle 2024-25
Prizm #234 Silver (Marginal), Rivera 1992 Bowman #302 (Marginal, 8s 23% of the pop), Mendoza 2026 Topps #301 (Thin,
spec to verify), Brady 2000 Bowman Chrome #236 (Aidan's call: a $2,870 stake), LeBron and Curry 2025-26 Topps Chrome
X-Fractors and Basketball Refractors (raw not read). Usage: python3 notes45.py"""
import json, os
from r2gnotes import write_notes, money, signed, pct, A
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "psa-44.json")))
LEAD = {
 "rodgers-2005-topps-431": "Topps flagship rookie, base (#431), the most-sold Aaron Rodgers card at PSA this quarter (93 PSA 10 sales in 90 days) and a $20 raw card. First Rodgers card on the board.",
 "judge-2017-tc-169-refractor": "Topps Chrome rookie, Refractor (#169), the unnumbered Refractor of the Chrome base that is on the board ($352 PSA 10, 120 sales). A $450 raw card: the stake is the risk, and the raw median is six eBay sales in 45 days.",
 "ohtani-2018-big-league-141": "Big League paper rookie, base (#141), the cheapest 2018 Ohtani Topps-brand rookie with graded volume; the Topps #700, Update, Bowman, Chrome Update HMT1, Heritage and Allen & Ginter rookies are on the board.",
 "ohtani-2018-stadium-club-138": "Stadium Club rookie, base (#138), full-bleed photo stock from his rookie year. 27 PSA 10 sales in 90 days, just over the floor.",
 "ohtani-2018-opening-day-200": "Opening Day paper rookie, base (#200), the retail version of the Topps #700 rookie (same photo, Opening Day logo) at a fifth of the price: $60 raw against the #700's $109.",
}
TAIL = {
 "rodgers-2005-topps-431": "A 33% gem rate against a 15% break-even on a $70 all-in, so the trade is the $275 ten against a $66 nine. The latest 10 sold for $212 and the window ran $160 to $540; price the exit at $250, not the median. 2005 Topps has soft corners and print snow on the dark background, which is why 27% of the pop sits at 8 or lower: buy only sharp copies.",
 "judge-2017-tc-169-refractor": "A 79% gem rate (3% of the pop at 8 or lower) against a 38% break-even, and a $530 nine that covers the $520 all-in on its own, so the downside is the raw price, not the grade. Only six raw sales in 45 days at $450: buy on a current comp, and remember the Chrome base ($352 ten on 120 sales, $125 raw) is the higher-volume version of the same card. Pay the $59.99 Standard fee for the $500-plus declared value.",
 "ohtani-2018-big-league-141": "A 73% gem rate against a 41% break-even: the $338 ten nets about +$95 and the miss costs about $67, with 6% of the pop at 8 or lower. The $300 latest 10 and the $244 low of the window say the median is the high end; the trade still clears at $300.",
 "ohtani-2018-stadium-club-138": "The thinnest clear of the Ohtani paper rookies: 40% gem against a 29% break-even, 15% of the pop at 8 or lower, and the latest 10 sold at $261, the low of the window, where the expected value is about zero. Grade only copies that show clean corners and centring under a loupe; at $70 raw the stake is small, the margin is smaller.",
 "ohtani-2018-opening-day-200": "Marginal: 52% gem against a 47% break-even, +$5 a card on paper and 20% of the pop at 8 or lower. The 71 PSA 10 sales in 90 days are real volume, and the 10 ran $200 to $427 with the latest at $295, so the trade works only when the exit is above $250. A card to watch, not to send in bulk.",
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
