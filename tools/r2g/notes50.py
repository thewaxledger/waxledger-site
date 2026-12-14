"""Notes for the cards added Dec 14 from the wide football / basketball search Aidan asked for that day ("dig deep",
strong passes only), from psa-50.json. Lite pulls (newest 30 PSA 10 / 10 PSA 9 medians, pop report; no PSA raw page);
raw from eBay sold listings read Dec 14 (45 days, graded / lot / numbered titles excluded by title).

How the search ran: sequential-spec sweeps with getPriceSummary alone over the rookie ranges of 2020-2023 Prizm
Football base and Silver, 2020 / 2023 / 2024 / 2025 Optic base and Holo, 2019-2021 and 2024-25 Prizm Basketball,
2023-24 Optic Basketball (about 2,300 specs), then pop-report searches for some 370 "year set player" terms and a price
summary for every non-autograph spec they returned, colour parallels included (about 3,400 more), and a nine-parallel sweep of the star veterans and top rookies in 2025-26 Topps Chrome Update Basketball. Pop for anything
with 20+ PSA 10 sales at $70+, a "max raw for Grade" from the site model, eBay raw for the ones with headroom, a lite
pull for the ones that still cleared. What was screened and left off is in dec14-screen.json so it is not re-pulled.

The pattern in what passed: retail-only colour parallels and Topps Now cards with a 60-90% gem rate and a $6-$20 raw
price. Base, Silver and Holo rookies of the same players fail: their raw price already carries the grading spread.
All cards go on with an add-only append (integrate.py not run). Usage: python3 notes50.py"""
import json, os
from r2gnotes import write_notes, money, signed, pct, A
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "psa-50.json")))
LEAD = {
 "williams-2024-select-25-black-green-shock": "Retail Shock parallel (unnumbered, Concourse level #25) of the Bears quarterback's Select rookie: a $20 raw card with a $161 PSA 10 on 36 sales, and 73% of the graded copies are tens.",
 "williams-2024-select-25-black-red-shock": "Black & Red Shock parallel (unnumbered, Concourse #25) of Caleb Williams' Select rookie: $16 raw, $169 PSA 10 on 36 sales, 59% gem.",
 "williams-2024-select-25-red-blue-shock": "Red & Blue Shock parallel (unnumbered, Concourse #25) of Caleb Williams' Select rookie: $15 raw, $173 PSA 10 on 25 sales, 62% gem.",
 "castle-2024-optic-254-holo": "Optic Holo Rated Rookie (#254) of the Spurs guard, last season's Rookie of the Year: a $15 raw card with a $180 PSA 10 on 25 sales.",
 "flagg-2025-topps-now-roty": "Topps Now card numbered ROTY (print-to-order, sold on Topps.com) of the Mavericks rookie: a $6 raw card whose PSA 10s sell at a $136 median on 53 sales, and 87% of the graded copies are tens.",
 "flagg-2025-topps-silver-pack-tc-cf": "Silver Pack card (1980-81 Topps Chrome design, TC-CF) from 2025-26 Topps Basketball: $73 raw, $320 PSA 10 on 86 sales, 51% gem.",
 "harper-2025-topps-chrome-sapphire-selections-ss2": "Sapphire Selections insert (SS-2, unnumbered) of the Spurs rookie from 2025-26 Topps Chrome Sapphire: about $200 raw, a $592 PSA 10 median on 30 sales, and 81% of a small pop are tens.",
 "flagg-2025-topps-chrome-update-151-xfractor": "X-Fractor (unnumbered) of Flagg's Chrome Update rookie (#151; the Update base and Refractor are on the board): $78 raw, a $565 PSA 10 median on 36 sales.",
 "wembanyama-2023-select-87-green-white-purple": "Green/White/Purple Prizm (unnumbered retail parallel, Concourse #87) of Wembanyama's Select rookie: $75 raw, $295 PSA 10 on 32 sales, 62% gem.",
 "wembanyama-2023-prizm-136-orange-ice": "Orange Ice Prizm (unnumbered) of Wembanyama's Prizm rookie: about $650 raw, a $1,650 PSA 10 median on 43 sales, 53% gem.",
}
TAIL = {
 "williams-2024-select-25-black-green-shock": "The PSA 10 has climbed through the fall: $120 to $150 in early October, $150 to $200 in November, $160 to $225 on the seven December sales (latest $190 on Dec 11). The gem rate is what carries it: 314 of 431 graded copies are tens, so a miss is the exception, and a $50 nine gets most of the stake back. Raw copies sold 51 times in 45 days at a $19.95 median ($15 to $22 for the middle half; titles must say Concourse or #25, the Premier #114 and Club #216 levels are separate PSA specs). Buy under $22, check the corners on the dark border, sell on return. The pop is small (431), so the price will give as more are graded: at a $120 ten the expected value is still about +$1.",
 "williams-2024-select-25-black-red-shock": "Steady rather than rising: the 30 newest PSA 10 sales run $133 to $250 with the median at $169 and the latest at $172 (Dec 13). 374 of 635 graded copies are tens, a lower rate than the Black & Green Shock (73%) on a bigger pop. Raw copies are the most plentiful of the three Shock colours: 104 eBay sales in 45 days at a $16.33 median ($15 to $20 for the middle half, Concourse #25 titles only). Buy under $18 and sell on return; a $53 nine loses about $27.",
 "williams-2024-select-25-red-blue-shock": "Exactly on the volume floor: 25 PSA 10 sales in 90 days, $130 to $220, the six December sales $168 to $200 (latest $187.50 on Dec 13). One slow month would move it to Thin market, so treat the verdict as the weakest of the three Shock colours. 301 of 483 graded copies are tens. Raw: 65 eBay sales in 45 days at a $15 median (Concourse #25 titles only). Buy under $17.",
 "castle-2024-optic-254-holo": "Also exactly on the volume floor (25 sales, $141 to $348, latest $200 on Dec 12), and the expected value is small for the stake. The weak leg is the nine: the median of the newest ten is $49, but the two newest sold for $21.75 and $29 on Dec 13; at a $30 nine the expected value falls to about +$6 and the verdict to Marginal. 405 of 847 graded copies are tens. Raw Holos sold 72 times in 45 days at a $15.10 median ($13.50 to $17.50 for the middle half). Grade only clean, centred copies bought under $16. His Prizm Silver #234 is also on the board, at a much higher raw price.",
 "flagg-2025-topps-now-roty": "The PSA 10 is falling as the pop grows: $150 to $183 in mid-November, $87 to $140 on the 13 December sales, latest $115.50 (Dec 12), so the $136 median overstates today's exit. At a $110 ten the expected value is still about +$13; under about $88 it is a loss. The gem rate is the reason it works and the reason the price slides: 2,122 of 2,452 graded copies are tens, so nearly every clean copy sent in becomes another ten for sale. Raw copies sold 112 times in 45 days at a $6.27 median ($5.50 to $7.50 for the middle half), so the stake is the $50 of grading and shipping. Send now at the Value tier, sell on return, and check the newest PSA 10 sales first.",
 "flagg-2025-topps-silver-pack-tc-cf": "High volume for a $320 card (86 PSA 10 sales in 90 days), drifting down: the newest 30 run $277 to $374 against a $351 90-day average, and the three Dec 11 sales were $277, $307 and $320. At a $290 ten the expected value is about +$11 and the verdict Marginal, so the margin here is thin on price even though it is wide on volume. An $85 nine gets about half the stake back. Raw: 23 eBay sales in 45 days at a $72.51 median ($60 to $99 for the middle half; a small sample for a card this liquid graded). Buy under $70, centred, and re-check the PSA 10 price before sending.",
 "harper-2025-topps-chrome-sapphire-selections-ss2": "Two cautions on a wide paper margin. First, the price has stepped down: the PSA 10 sold for $680 to $900 through October and $415 to $530 on the twelve sales since Nov 9 (latest $475 on Dec 8), so the $592 median is stale; at a $480 ten, graded at the $39.99 Value tier, the expected value is about +$58. Second, the raw price rests on nine eBay sales in 45 days ($153.50 to $290, median $202.50); the Chrome Update Sapphire set has its own SS-2 Harper under a separate PSA spec, sellers title the two alike, and it sells at about the same price ($200 on 13 sales), so check the back before buying. What holds it up: 180 of 223 graded copies are tens, and the nine sells for $260 to $360 (five sales), so a miss loses about $58 instead of the whole stake. A $250 outlay per card; grade only copies bought near $200.",
 "flagg-2025-topps-chrome-update-151-xfractor": "Every one of the 36 PSA 10 sales is since Nov 6 (PSA catalogued Chrome Update in October): mostly $630 to $730 in the first two weeks (one at $230), $490 to $603 on the twelve December sales, latest $490 (Dec 13). The median sits above PSA's $500 Value cap, so the model charges the $59.99 tier; at a $490 ten the fee drops to $39.99 and the expected value is about +$43, so the slide has not cost the verdict yet. The gem rate is the risk: 283 of 907. Raw is the most liquid of the cards added today: 199 eBay sales in 45 days at $77.90 ($70 to $86 for the middle half; titles with #151 or Update, the Chrome #251 X-Fractor is a separate card, also on the board). Buy under $80, centred; a $126 nine loses about $54.",
 "wembanyama-2023-select-87-green-white-purple": "Steady to rising: $199 to $345 in late September and October, $275 to $375 in November, the three December sales $300 to $315. 1,492 of 2,415 graded copies are tens. An $80 nine gets about half the $125 stake back (one sold for $15 on Nov 29, an outlier). Raw: 25 eBay sales in 45 days at a $75 median ($73 to $80 for the middle half), a tight range. Buy under $78. The Concourse base and Silver are on the board separately.",
 "wembanyama-2023-prizm-136-orange-ice": "The biggest stake of the cards added today: $720 all-in at the $59.99 tier. The PSA 10 has eased: $1,376 to $2,000 in late October, $1,549 to $1,825 in November, and the last three (Dec 8 to 9) were $1,475, $1,475 and $1,550; at a $1,475 ten the expected value is about +$34 and the verdict Marginal. The nine is firm at $543 to $629 on the ten newest sales, so a miss loses about $270 and not the stake. Raw: 19 eBay sales in 45 days at a $650 median ($590 to $800 for the middle half). At $650 this is a narrow pass; it is a clear one only for centred copies with clean edges bought at $600 or less.",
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
    write_notes("psa-50.json", {k: v for k, v in LEAD.items()}, CLOSE, "Dec 14")
