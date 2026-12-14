"""Note for the one football card added Dec 13 at Aidan's request: Fernando Mendoza 2026 Topps #301 (flagship base
rookie), from the Dec 7 lite pull already saved in psa-44.json (spec 17205351, "2026 Topps 301 Fernando Mendoza":
newest 30 PSA 10 / 10 PSA 9 medians, pop report) with raw from eBay sold listings read Dec 7 (174 sales in 45 days).
No new pull was possible on Dec 13: the desktop bridge and the Chrome extension were both disconnected, so PSA and eBay
could not be reached; the card goes on with its Dec 7 numbers and asOf, and is first on the list for the next refresh
(full pull, and a check that the PSA 10 sales under the spec are the base card and not an image variation).
Added with an add-only append (integrate.py not run). Usage: python3 notes48.py"""
import json, os
from r2gnotes import write_notes, money, signed, pct, A
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "psa-44.json")))
LEAD = {
 "mendoza-2026-topps-301": "Topps flagship base rookie (#301) of the first pick in the 2026 draft: a $2 raw card whose first PSA 10s sold at a $400 median, on 20 sales and a PSA pop of 153.",
}
TAIL = {
 "mendoza-2026-topps-301": "The whole trade is the early-pop premium: 70 PSA 10s exist and 20 sold in 90 days between $200 and $768, while the raw card sold 174 times in 45 days at a $2 median. Raw cost is nothing, so the stake is the $50 grading and shipping; a 9 at $65 gets nearly all of it back. The PSA 10 price will fall as the pop grows, and a base flagship card can be graded by the thousand: at a $150 ten the expected value is still about +$22 at this gem rate, at $100 it is about +$6, under about $85 it is a loss. Send centred copies now at the Value tier and sell on return; do not hold. Numbers are from Dec 7 and the PSA 10 sales under this spec have not yet been checked one by one against image variations.",
}
CLOSE = {}
for key in LEAD:
    d = D[key]
    p10, p9, raw = d["med10"], d["med9"], d["rawMed"]
    gem = d["pop10"] / d["popTotal"]; fee = A["feeHigh"] if p10 > A["feeCap"] else A["fee"]
    allIn = raw + fee + A["ship"]; net10 = p10 * (1 - A["haircut"]) * (1 - A["sellFee"]); netMiss = p9 * A["missReal"] * (1 - A["sellFee"])
    ev = gem * net10 + (1 - gem) * netMiss - allIn; be = (allIn - netMiss) / (net10 - netMiss)
    nine = f"a {money(p9)} nine " + (f"clears it by about {money(netMiss - allIn)}" if netMiss >= allIn else f"loses about {money(allIn - netMiss)}")
    txt = f"Thin market, passes on value: a {money(p10)} PSA 10 nets about {money(net10 - allIn)} over the {money(allIn)} all-in, {nine}, and {pct(gem)} gem against a {pct(be)} break-even gives {signed(ev)} expected value."
    low = (d["popTotal"] - d["pop10"] - d["pop9"]) / d["popTotal"]
    if low >= 0.09:
        stress = gem * net10 + (d["pop9"] / d["popTotal"]) * netMiss + low * 0.4 * netMiss - allIn
        txt += f" {pct(low)} of the PSA pop is an 8 or lower and the model prices every miss as a 9; with those valued at 40% of a 9 the expected value is {signed(stress)}."
    CLOSE[key] = txt + " " + TAIL[key]
if __name__ == "__main__":
    write_notes("psa-44.json", LEAD, CLOSE, "Dec 7")
