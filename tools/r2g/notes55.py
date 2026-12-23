"""Notes for the four cards added Dec 23 from the screen of Aidan's Dec 17 parallel list (candidates-dec17.js; the
whole screen is in screen-2026-12-23.txt), from psa-54.json. Lite pulls (newest 30 PSA 10 / 10 PSA 9 medians, pop
report; no PSA raw page); raw from eBay sold listings read Dec 23 in the pane (45 days, graded / lot / colour titles
excluded by title).

What the screen found: of 103 veteran and rookie Refractor / X-Fractor / Hot Pink X-Fractor parallels in 2025 Topps
Chrome Football, 2026 Topps Chrome Baseball and 2025-26 Topps Chrome Basketball, four have 25 or more PSA 10 sales
in 90 days (Dart #306 Refractor 36, Ohtani 2026 #1 Refractor 33, Cam Ward #314 Refractor 30, Shedeur Sanders #315
Refractor 29) and two more are between 10 and 24 (Mahomes #148 Refractor 19, Ohtani 2026 #1 X-Fractor 15). Ward and
Sanders fail on expected value (23 to 24% gem rates against $150 and $120 PSA 10 medians) and are left off; the other
four go on. Aidan's pattern cards (Mahomes and Allen Hot Pink X-Fractors, McGonigle 2026 Chrome #16 Refractor) have 3,
5 and 5 PSA 10 sales and stay off the board; their numbers are in the Dec 23 report and the screen file. Everything
else on the list has 0 to 8 PSA 10 sales. Add-only append (integrate.py not run). Usage: python3 notes55.py"""
import json, os
from r2gnotes import write_notes, money, signed, pct, A
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "psa-54.json")))
LEAD = {
 "ohtani-2026-tc-1-ref": "Unnumbered Refractor of card #1 in 2026 Topps Chrome: a $17 raw card with a $279 PSA 10 median on 33 sales, and half the graded copies are tens.",
 "dart-2025-tc-306-ref": "Unnumbered Refractor of the Giants quarterback's 2025 Topps Chrome rookie (#306): $20 raw, a $318 PSA 10 median on 36 sales, but only 22% of the graded copies are tens.",
 "mahomes-2025-tc-148-ref": "Unnumbered Refractor of Mahomes' 2025 Topps Chrome base (#148), one of the veteran parallels Aidan asked to be screened: $12.50 raw, a $335 PSA 10 median on 19 sales, 35% gem.",
 "ohtani-2026-tc-1-xf": "X-Fractor (the mega-box parallel, unnumbered) of Ohtani's 2026 Topps Chrome #1: $17.50 raw, a $170 PSA 10 median on 15 sales, 48% gem.",
}
TAIL = {
 "ohtani-2026-tc-1-ref": "The PSA 10 is wide: the newest 30 run $182.50 to $500 (Nov 1 to Dec 17) with the latest at $200, so the $279 median is a middle, not a floor, and the three newest sales are under it. The raw read is 74 eBay sales Dec 15 to 22 at $17.25 with the Cosmic Chrome and Samurai Japan Refractors that share a search excluded; PSA has 354 graded, 178 of them tens. The break-even is 19% against a 50% gem rate: a 10 nets about $127 over the $67 all-in and a 9 at $50 loses about $30, so the card pays on the gem rate and the exit price, both of which are still settling six weeks after release.",
 "dart-2025-tc-306-ref": "Marginal, not a Grade: the gem rate (412 tens in 1,847 graded) is within three points of the 19.5% break-even, so the expected value is +$5 a card and one bad centering run wipes it out. The PSA 10 has held: the newest 30 run $5.40 (one mis-listed sale) to $455, latest $295 on Dec 17, and 36 sales in 90 days is real volume; the PSA 9 median is $45 on 75 sales. Raw is $20 on 126 eBay sales Dec 11 to 22. Also screened Dec 23 and left off: his X-Fractor (11 PSA 10 sales, $261 average, raw $15 on 108) and Hot Pink X-Fractor (8 sales, $256 average, raw $19.99 on 32), both without a pop read.",
 "mahomes-2025-tc-148-ref": "Thin market: 19 PSA 10 sales in 90 days, six short of the floor, on a card whose PSA 10 ranges $191 to $450 (median $335, latest $191.29 on Dec 13, the low of the window). The pop is small (506 graded, 175 tens) and the raw copy is $12.50 on 160 eBay sales Dec 8 to 22, so the stake is $62.50 and a 10 nets about $171; a 9 at $52.50 loses about $24. His Hot Pink X-Fractor, the card Aidan named, has three PSA 10 sales at $250 to $260 and a $58 PSA 9 (3), with one raw sale read ($39.99 in a two-card lot): not enough to price. The X-Fractor has four PSA 10 sales at $272 average.",
 "ohtani-2026-tc-1-xf": "Thin market and thin margin: 15 PSA 10 sales in 90 days ($136 to $220, median $170, latest $157 on Dec 15) and five PSA 9 sales at $46, on a 153-card pop with 73 tens. At $17.50 raw (155 eBay sales Nov 18 to Dec 22, mega boxes and the Blue and Black X-Fractors excluded) the all-in is $67.50, a 10 nets about $51 and the expected value is +$7; the break-even is 42% against a 48% gem rate, so it is a coin toss with a small edge. The Refractor of the same card (above) is the better version of the same bet.",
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
    print(key, head, round(ev, 1), round(gem, 3), round(be, 3))
if __name__ == "__main__":
    write_notes("psa-54.json", {k: v for k, v in LEAD.items()}, CLOSE, "Dec 23")
