"""Note for the one basketball card added Dec 13 from the Dec 13 candidate screen (screen-2026-12-13.json): Dylan Harper
2025-26 Topps Chrome Update #152 Refractor (spec 16972351), a full pull (newest 50 PSA 10 / 25 PSA 9 / 15 raw) in
psa-49.json with raw from eBay sold listings read Dec 13 (85 sales in 45 days, titles with #152 and Refractor, colour
parallels excluded). The same screen left off: Edgecombe #153 Refractor (10 PSA 10 sales at $404, a Thin-market
candidate once it has a pull), Knueppel #154 Refractor (9), Bailey #155 Refractor (1); the 2026-27 Topps Basketball
flagship rookies (Dybantsa #256 3 sales, Boozer #258 4, Wilson #259 1, Peterson #257 1); Hoops is not in PSA's pop
search yet; 2024/2025 Bowman University Chrome football rookies (0 to 2 sales each). Added with an add-only append
(integrate.py not run). Usage: python3 notes49.py"""
import json, os
from r2gnotes import write_notes, money, signed, pct, A
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "psa-49.json")))
LEAD = {
 "harper-2025-topps-chrome-update-152-refractor": "Unnumbered Refractor of the second pick's Chrome Update rookie (the Chrome #252 Refractor is on the board at a higher price): a $39 raw card with a $439 PSA 10 median on 27 sales.",
}
TAIL = {
 "harper-2025-topps-chrome-update-152-refractor": "The price is sliding: the 27 PSA 10 sales run from $850 (Sep 18) through $600 to $700 in early November to $375 to $395 on the newest five (Dec 6 to 11), so the $439 median overstates today's exit; at $385 the expected value is about +$45 and the break-even gem rate 14%. 42% gem on a pop of 503 (39 of them an 8 or lower). Raw copies are plentiful (85 eBay sales in 45 days at $39, $14 to $190; the cheap end includes some RWB Refractors the title filter cannot separate). Grade only well-centred copies bought under $40, sell on return, and re-check the PSA 10 price first: it has lost 40% since early November.",
}
CLOSE = {}
for key in LEAD:
    d = D[key]
    p10, p9, raw = d["med10"], d["med9"], d["rawMed"]
    gem = d["pop10"] / d["popTotal"]; fee = A["feeHigh"] if p10 > A["feeCap"] else A["fee"]
    allIn = raw + fee + A["ship"]; net10 = p10 * (1 - A["haircut"]) * (1 - A["sellFee"]); netMiss = p9 * A["missReal"] * (1 - A["sellFee"])
    ev = gem * net10 + (1 - gem) * netMiss - allIn; be = (allIn - netMiss) / (net10 - netMiss)
    nine = f"a {money(p9)} nine " + (f"clears it by about {money(netMiss - allIn)}" if netMiss >= allIn else f"loses about {money(allIn - netMiss)}")
    txt = f"Passes: a {money(p10)} PSA 10 nets about {money(net10 - allIn)} over the {money(allIn)} all-in, {nine}, and {pct(gem)} gem against a {pct(be)} break-even gives {signed(ev)} expected value."
    low = (d["popTotal"] - d["pop10"] - d["pop9"]) / d["popTotal"]
    if low >= 0.07:
        stress = gem * net10 + (d["pop9"] / d["popTotal"]) * netMiss + low * 0.4 * netMiss - allIn
        txt += f" {pct(low)} of the PSA pop is an 8 or lower and the model prices every miss as a 9; with those valued at 40% of a 9 the expected value is {signed(stress)}."
    CLOSE[key] = txt + " " + TAIL[key]
if __name__ == "__main__":
    write_notes("psa-49.json", LEAD, CLOSE, "Dec 13")
