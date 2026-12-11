"""Notes for the one hockey card added Dec 11 from the full PSA pulls in psa-47.json (the other pull there, Lane Hutson
2024-25 Upper Deck #229 Young Guns, is a board card already: it was refreshed in place with refresh.py, Fail -> Marginal
on a $146 PSA 9 median, raw $92 on 83 eBay sales, 33% of the pop an 8 or lower) (newest 50 PSA 10 / 25 PSA 9 medians, pop
report) with raw from eBay sold listings read Dec 11 in the browser pane (last 45 days, Young Guns base only: graded,
Canvas, Exclusives, High Gloss, Outburst, French, Jumbo, Renewed and lot titles excluded): Cole Caufield 2021-22 Upper
Deck Series 1 #201 Young Guns, screened on PSA's price summary with 53 PSA 10 sales in 90 days and Marginal on the
model; it goes on the board as Marginal so the numbers are in front of members.
Screened Dec 11 and left off: Beniers 2022-23 Upper Deck #213 (29 PSA 10 sales at $58), Alonso 2019 Topps Chrome #204
(99 at $26), Lindor 2015 Topps Chrome #202 (10), Risacher, Sarr and Sheppard 2024-25 Prizm base (0 to 1), Dominguez 2024
Topps Chrome #89 (6), Alvarez 2020 Topps Chrome Update U53 (5). Griffin 2024 Bowman Draft Sapphire BDC22 (board card)
hit the sales 429 twice and is still due; its raw re-read Dec 11 is $134.99 on 5 eBay sales. Usage: python3 notes47.py"""
import json, os
from r2gnotes import write_notes, money, signed, pct, A
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "psa-47.json")))
LEAD = {
 "caufield-2021-ud-201-yg": "Upper Deck Series 1 rookie, Young Guns (#201), the Canadiens winger's base rookie: 53 PSA 10 sales in 90 days at a $274 median from a $37 raw card, the most liquid Young Guns on the board after Bedard and Celebrini.",
}
TAIL = {
 "caufield-2021-ud-201-yg": "A $274 ten nets about $103 over the $87 all-in and the $72 nine loses $34, so 30% gem against a 25% break-even is +$7 a card: three misses for every hit, and the hit pays for them with little left. The latest 10 sold at $200, the bottom of the window ($200 to $358), where the expected value is about –$10; the trade only works above a $260 ten. 14% of the pop is an 8 or lower. Buy raw only under $30 and only centred copies; Young Guns chip at the corners.",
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
    write_notes("psa-47.json", LEAD, CLOSE, "Dec 11")
