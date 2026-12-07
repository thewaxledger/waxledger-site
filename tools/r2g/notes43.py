"""Notes for the psa-43.json batch (Dec 6): two of the five Donruss base Rated Rookies screened Dec 4 with
getPriceSummary (25+ PSA 10 sales in 90 days) and pulled in full on Dec 6. Raw prices are eBay sold
(LH_Sold=1&LH_Complete=1) read Dec 6 in the browser pane, graded, parallel and Optic listings excluded by title.
Pulled Dec 6 and still due (PSA's sales endpoint 429'd at 67 calls): Jayden Daniels 2024 Donruss #389 12177872
(83 PSA 10 sales at a $35 average, raw $1.99 on 40 eBay sales), Bo Nix #369 12196336 (64 at $47, raw $1.50 on 41),
Jaxson Dart 2025 Donruss Optic #273 15193296 (42 at $83, raw $1.25 on 36). Usage: python3 notes43.py"""
from r2gnotes import write_notes
LEAD = {
 "williams-2024-donruss-327": "Donruss paper Rated Rookie, base (#327). The most-sold 2024 Donruss quarterback at PSA: 104 PSA 10 sales in 90 days, more than his Optic base. His 2024 Prizm Silver and Optic Holo are on the board.",
 "maye-2024-donruss-379": "Donruss paper Rated Rookie, base (#379); the Optic #229 base and the Prizm Silver are on the board.",
}
CLOSE = {
 "williams-2024-donruss-327": "Fails on value, narrowly: the 10 is $125 on the newest 50 sales ($112 average over 104) and the 9 $28.50, so the 10 pays $34 over the $53 all-in and the 9 loses $32; the 38% gem rate (1,911 of 4,998) is 10 points under the 48% break-even, –$7 a card expected. The PSA 10 has run from $72 to $150 in the window with the latest at $141, so a $140 PSA 10 flips it to a thin positive; eights are 6% of the pop. A $3 card to buy centred and hold raw until the 10 holds $140.",
 "maye-2024-donruss-379": "Fails on value: a $67 PSA 10 (114 sales, $24 to $135, latest $51) nets $47 after fees and the haircut against a $52 all-in, so even a 10 loses $5 and the 9 ($16) loses $40; the 44% gem rate is against a break-even that cannot be reached. The same shape as his Optic base: volume without margin. Keep raw.",
}
write_notes("psa-43.json", LEAD, CLOSE, "Dec 6")
