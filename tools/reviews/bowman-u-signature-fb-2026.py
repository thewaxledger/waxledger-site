"""Add the 2026 Bowman U Signature Football deep review to the master page (idempotent).
Written Dec 3, the day before release (Dec 4; Topps presale Nov 2 at $379.99, $389.99 on release day). Structural review
with presale box prices only: eBay sold listings (LH_Sold=1&LH_Complete=1) were read in the browser pane on Dec 3 for the
hobby box, the mega box and the cases, and for the comp set (2026 Bowman U Best Football boxes and Arch Manning's Bowman U
Best autographs). No 2026 Bowman U Signature single has sold yet, so every single is pending. No pack odds are published.
Refresh with eBay sold medians for the box and the Manning / Carr / Mensah / Underwood Signatures once a week of sales
exists."""
import json, re
import os
P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'src/index.src.html')
s = open(P).read()

REVIEW = {
 "kind": "Review", "n": "2026 Bowman U Signature Football", "when": "Out Dec 4 · presale prices Dec 3", "score": "4.8",
 "facts": [
  "Hobby: six packs of 5 with six autographs, 8 boxes a case. Topps presale $379.99 on Nov 2, $389.99 on release day (Dec 4) per Checklist Insider. eBay sold: $449.99 median on 14 single presale hobby boxes Nov 3 to Dec 2 ($346.55 to $599.99; $449.99 on the 8 sold Nov 20 to Dec 2). One 8-box case $4,299 (Nov 7, $537 a box)",
  "Mega: six packs of 5, 20 boxes a case; Topps says a case averages 20 autographs, about one a box, which the box itself does not promise. eBay sold: one mega box $90 (Dec 2); 20-box mega cases $1,299.99 (Nov 30) and $1,650 (Dec 2), $65 to $82.50 a box",
  "Comp: 2026 Bowman U Best Football (out Oct 30), four autographs a hobby box, $299.99 median on 46 single-box sales Oct 29 to Dec 3 ($269 to $399.99). Signature asks $150 more for two more autographs and the bigger checklist",
  "100-card base set of current college players (Arch Manning #31, CJ Carr #55, Darian Mensah #42, Bryce Underwood #100, Dante Moore #38, LaNorris Sellers #12, Bo Jackson #60), 85 schools, plus 27 Legends short prints (Brady, Peyton and Eli Manning, Tebow, Barry Sanders, Staubach). Parallels: Red White & Blue, Bronze /299, Teal /250, Aqua /199, Blue /150, Purple /125, Green /99, Pink /75, Gold /50, Orange /25, Black /10, Red /5, Platinum 1/1",
  "Autographs: Bowman U Signatures (192 cards, the box's main set, colours Blue /150 down to Platinum 1/1), Chrome Autographs (47), Signature Relic Autographs (38), Legends Short Print Autographs (24), Heisman Legends Autographs (19: Barry Sanders, Woodson, Bryce Young, Jayden Daniels, Manziel, Staubach), Legends Relic Autographs (10), Fan Autographs (4: Erin Andrews, Luke Combs, Mike Greenberg, Tim McGraw), Signature Tribute Relic Autographs (1: Tom Brady, Michigan, Gold /5 and down)",
  "Inserts: Bowman Box Scores, Signature Moments, Built Different and Pulse of the Program (25 each, Gold /50 and down), Heisman Legends (23, SuperFractor 1/1). No pack odds published, so no print-run read",
  "Comp for the top autograph: Arch Manning's 2026 Bowman U Best 'Best of 2026' autograph, about $205 median on 46 eBay sales Nov 9 to Dec 3 of the base and the Aqua /199, Blue /150, Pink /175 and Green /99 colours ($135.50 to $450, nearly all unredeemed redemptions); Gold /50 $640 to $650 (3 sales), Big Kahuna $449 to $600 (7), Teal /15 $787, Orange $676. No 2026 Signature single has sold yet"
 ],
 "bars": [["Player class", 6.0], ["Hit quality", 5.0], ["Print run", 4.5], ["Price vs. value", 4.0]],
 "deep": {
  "lede": "Written Dec 3, the day before release, with presale box prices and no singles. Bowman U Signature revives the 2000s Bowman Signature name for the NIL college set: six packs of five for $389.99 at Topps ($449.99 on eBay presale, 14 sales) with six autographs, a 192-card Signatures checklist that spans 85 schools, and Arch Manning, CJ Carr, Darian Mensah and Bryce Underwood at the top of it. The case for it is the autograph count: six a box, some on-card, at $65 an autograph on the Topps price and $75 on the street. The case against it is the same arithmetic run the other way. Bowman U Best, six weeks old, gives four autographs from a comparable player pool for $300 a box, and its Manning autograph is a $205 card while the typical name on its checklist sells for single digits. Signature has 192 names in its main autograph set; the box is six draws from that list, and most of the list is a $3 to $10 card. Topps publishes no odds, so there is no print-run read and no way to say how often the Manning, Carr or Legends autographs land. The score is a first read on structure and the Bowman U Best comp; it moves when the first week of singles sells.",
  "sections": [
   {"h": "Tier 1 · The cards worth opening a box for", "items": [
    {"c": "Arch Manning #31 · Bowman U Signatures BS autograph, Chrome Autograph BCA-AM, Signature Relic Autograph, and the Gold /50 to Platinum 1/1 colours", "p": "Prices pending. Comp: Manning 2026 Bowman U Best autograph about $205 median on 46 sales Nov 9 to Dec 3 (base and lower colours, $135.50 to $450); Gold /50 $640 to $650 (3 sales)",
     "w": "The card the box is bought for and the one with a real comp. His Bowman U Best autograph settled at $200 within three weeks of release, with the Gold /50 at three times that; a Signature on-card version should open at or above it, then follow the same slide as breakers list theirs. Buy the single in week two, not the box."},
    {"c": "CJ Carr #55 (Notre Dame), Darian Mensah #42 (Miami), Bryce Underwood #100 (Michigan), Dante Moore #38 (Oregon) · Signatures and Chrome Autographs", "p": "Prices pending; no Signature single has sold",
     "w": "The quarterbacks behind Manning. Their Bowman U Best autographs are the guide to where these land, and that guide says a two-tier market: Manning at $200 and the next names at $20 to $60. On-card and the chromium design should hold a small premium over Best's sticker autographs, not a multiple."},
    {"c": "Heisman Legends Autographs · 19 cards (Barry Sanders, Charles Woodson, Bryce Young, Jayden Daniels, Johnny Manziel, Roger Staubach, Earl Campbell, Marcus Allen), Refractor /10, Red /5, SuperFractor 1/1", "p": "Prices pending",
     "w": "The veteran autograph set that should hold its price: short checklist, numbered colours only to /10, and names (Sanders, Staubach, Campbell) whose autographs sell on the name rather than the product. No odds are published, so treat it as a case-level pull."},
    {"c": "Signature Tribute Relic Autograph · Tom Brady, Michigan, one card (Gold /5, Orange /4, Black /3, Red /2, Platinum 1/1) and Brady's Legends Short Print Autograph", "p": "Prices pending",
     "w": "Fifteen Brady relic autographs in the whole print run plus the Legends autograph. A four-figure card if it exists in your box; it decides nothing about whether to buy one."}
   ]},
   {"h": "Tier 2 · Mid-range: the relics, the legends and the numbered middle", "items": [
    {"c": "Signature Relic Autographs · 38 cards, Aqua /199 down to Platinum 1/1, and Legends Relic Autographs (10)", "p": "Prices pending",
     "w": "Player-worn relics with an autograph, numbered from /199. Every one is numbered, which keeps the floor above the plain Signatures, but a 38-card list of college players means most are $15 to $40 cards; the Manning and the Legends are the exceptions."},
    {"c": "Legends Short Print Autographs · 24 cards (Brady, Peyton and Eli Manning, Tebow, Flutie, Ed Reed, Michael Irvin), Refractor /10 and down", "p": "Prices pending",
     "w": "The second legends autograph set, on the 27-card Legends short-print design. Overlaps the Heisman set on several names; the two Mannings, Tebow and Reed are the ones with a market of their own."},
    {"c": "Numbered base parallels · Bronze /299, Teal /250, Aqua /199, Blue /150, Purple /125, Green /99, Pink /75, Gold /50, Orange /25, Black /10, Red /5", "p": "Prices pending",
     "w": "A thirteen-colour ladder on a 100-card base set with no odds published. In Bowman U Best the numbered base of anyone but Manning is a $2 to $8 card; expect the same here, with Manning's Gold /50 and under the only base parallels worth a search."},
    {"c": "Chrome Autographs · 47 cards (Manning, Carr, Mensah, Underwood, Bo Jackson, Boley, Bachmeier), parallels not yet listed", "p": "Prices pending",
     "w": "A shorter autograph set than the 192-card Signatures, on a chrome design, so the better of the two for the same player if the odds turn out comparable. Checklist Insider lists no parallels for it yet."}
   ]},
   {"h": "Tier 3 · Everything else in the box", "items": [
    {"c": "Plain Bowman U Signatures · 192 cards, the box's six autographs come mostly from here", "p": "Prices pending. Comp: Bowman U Best's non-Manning autographs are mostly $3 to $15 cards",
     "w": "The number that sets the box's value. Six autographs sounds like a lot until the list is 192 names from 85 schools; in Bowman U Best the same kind of list priced at single digits for everyone outside the top five quarterbacks. Price the box on six $8 cards plus the chance of a Manning."},
    {"c": "Base cards · 100 current players and the 27 Legends short prints, Red White & Blue parallel", "p": "Prices pending",
     "w": "Most of the thirty cards. Chrome-stock base of college players is a $1 card outside Manning, whose base will sell for a few dollars raw; the Legends short prints are the base cards with a small market of their own."},
    {"c": "Inserts · Bowman Box Scores, Signature Moments, Built Different, Pulse of the Program (25 each), Heisman Legends (23)", "p": "Prices pending",
     "w": "Four new insert names and one chase set. Unnumbered versions are $2 to $5 cards; the Gold /50 and under colours sell on the player, and the Heisman Legends SuperFractors are the only inserts likely to clear $100."}
   ]}
  ],
  "avoid": [
   "Paying $450 on eBay presale for a box Topps sells at $389.99 on release day. The presale premium is $60 for no information; release-day singles will tell you what the box is worth within a week.",
   "Counting six autographs as six hits. The Signatures checklist is 192 deep and Bowman U Best, the closest comp, priced its typical autograph in single digits. Six autographs from that list is one $8 card six times unless a Manning or a Legend lands.",
   "Buying the box to get Arch Manning. No odds are published, so the chance is unknown; his Bowman U Best autograph is a $205 card today and a Signature single will cost less than the box that might hold it.",
   "Reading the mega case's 'about one autograph a box' as a promise. Topps states the average for a 20-box case; the mega box itself lists no autograph. At $65 to $90 a box it is a parallel-and-insert rip.",
   "Treating redemption prices as card prices. Nearly every Manning comp above is an unredeemed redemption; the live card has not traded in volume and may land higher, or lower if the redemptions drag."
  ],
  "notes": [
   "Box contents (Checklist Insider, Topps): hobby six packs of 5 with six autographs, 8 boxes a case; mega six packs of 5, 20 boxes a case, cases averaging 20 autographs per Topps. On-card: Topps says the chromium series 'offers on-card content' without saying which sets; this review assumes some Signatures are on-card and some sticker.",
   "Box prices (eBay sold listings, read Dec 3 in the browser pane, LH_Sold=1&LH_Complete=1, 'hobby box' search, single boxes only): 14 single hobby box sales Nov 3 to Dec 2, $346.55, $399.99, $399.99, $410, $444.99, $449.87, $449.99, $449.99, $449.99, $469.95, $469.99, $497.99, $579.95, $599.99; median $449.99 (the 8 sold Nov 20 to Dec 2 also median $449.99, $399.99 to $579.95). One 8-box case $4,299 (Nov 7). Mega: one box $90 (Dec 2); 20-box cases $1,299.99 (Nov 30) and $1,650 (Dec 2). Topps: $379.99 presale Nov 2, $389.99 release day (Checklist Insider). Retailer asking prices Dec 3 (Checklist Insider's shop links, not sales): $449.99 to $489.99.",
   "Comps (eBay sold, read Dec 3): 2026 Bowman U Best Football single hobby boxes $299.99 median on 46 sales Oct 29 to Dec 3 ($269 to $399.99; a three-box lot at $270 each excluded). Arch Manning 2026 Bowman U Best 'Best of 2026' autograph BOA-AMA: 46 sales Nov 9 to Dec 3 of the base, Aqua /199, Blue /150, Pink /175 and Green /99 at a $205 median ($135.50 to $450); Gold /50 $639.99, $641, $649.99; Big Kahuna $449 to $600 (7 sales); Purple Lava /75 $225 and $330; Orange $676; Teal /15 $787. Nearly all are listed as unredeemed redemptions.",
   "Checklist (Checklist Insider, marked subject to change): base 1 to 100 (Cutter Boley #1, Sellers #12, Manning #31, Moore #38, Mensah #42, Carr #55, Bo Jackson #60, Jayden Maiava #97, Underwood #100), Legends short prints LC-1 to LC-27. Autograph sets with card counts: Bowman U Signatures 192, Chrome Autographs 47, Signature Relic Autographs 38, Legends Short Print Autographs 24, Heisman Legends Autographs 19, Legends Relic Autographs 10, Fan Autographs 4, Signature Tribute Relic Autographs 1. Inserts: Box Scores 25, Signature Moments 25, Built Different 25, Pulse of the Program 25, Heisman Legends 23. No pack odds published on Dec 3, so no print-run estimate.",
   "Dates: Dec 4 per Checklist Insider, Cardsmiths Breaks (presale from $449.99), Breaking Analytics and Midwest Cards ($474.95). Topps presale Nov 2.",
   "The scores are a first read on structure and the Bowman U Best comp. Player class is scored on Manning, Carr, Mensah, Underwood and Moore against a 192-name autograph list that is mostly unknowns. Hit quality on six autographs a box, some on-card, from a list whose comp set prices in single digits outside the top names, with the Heisman and Legends sets as the exceptions. Print run on no published odds and a 20-box mega case alongside the hobby. Price vs. value on $389.99 at Topps and $449.99 on eBay against $300 for four autographs in Bowman U Best. Pending after the first week: eBay sold medians with counts for the box and for the Manning, Carr, Mensah and Underwood Signatures.",
   "Verdict for now: a singles product with one card that matters. Buy the Manning Signature or Chrome Autograph in week two when breakers list theirs, as his Bowman U Best autograph went from the $300s to $205 in three weeks; buy a box at $389.99 from Topps if six college autographs is the rip you want, and not at $450 on presale. Investors: Bowman U Best at $300 is the same bet with less paid for it; wait for Signature's second-week box median before holding sealed."
  ],
  "src": "eBay sold listings read Dec 3, 2026 in the browser pane (LH_Sold=1&LH_Complete=1, sorted by sale date) for the 2026 Bowman U Signature Football hobby box, mega box and cases, the 2026 Bowman U Best Football hobby box and Arch Manning's 2026 Bowman U Best autographs, with counts and date ranges as stated; no 2026 Bowman U Signature single had sold. Box configuration, Topps presale and release-day prices, mega-case autograph average, checklist, card numbers and schools, parallels, autograph and insert sets: Checklist Insider (2026 Bowman U Signature Football guide), read Dec 3. Release date: Checklist Insider, Cardsmiths Breaks, Breaking Analytics, Midwest Cards, read Dec 3."
 }
}

MARK = '/* bowman-u-signature-fb-2026 */'
entry = ' ' + MARK + json.dumps(REVIEW, ensure_ascii=False, separators=(',', ':')) + ',\n'
if MARK in s:
    s = re.sub(r' ' + re.escape(MARK) + r'.*?\n', lambda m: entry, s, count=1, flags=re.S)
else:
    s = s.replace('var REVIEWS=[\n', 'var REVIEWS=[\n' + entry, 1)
open(P, 'w').write(s)
print('ok', len(s))
