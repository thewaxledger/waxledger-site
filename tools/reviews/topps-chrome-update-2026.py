"""Add the 2026 Topps Chrome Update Series Baseball deep review to the master page (idempotent).
Written Dec 7, two days before the Dec 9 hobby release. Structure, checklist and print runs are from Checklist
Insider and Cardsmiths Breaks (pack odds not published yet). Box prices are eBay sold presale listings read Dec 7 in
the browser pane (LH_Sold=1&LH_Complete=1, newest 240 per search, single sealed boxes only; multi-box lots, cases,
break spots excluded by title). Single-card prices are the first sales from First Day Issue jumbo boxes (shipped
Nov 27) and mega / value boxes that reached retail Dec 4 to 6: counts are small and every line says so.
Usage: python3 tools/reviews/topps-chrome-update-2026.py"""
import json, re
import os
P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'src/index.src.html')
s = open(P).read()

REVIEW = {
 "kind": "Review", "n": "2026 Topps Chrome Update Series Baseball", "when": "Out Dec 9 · presale boxes and first singles Dec 7", "score": "5.2",
 "facts": [
  "Hobby: 20 packs of 4 with one autograph, 12 boxes a case. $239.99 at Topps' Nov 2 presale ($199.99 last year); $370 median on eBay presale sales (38 single boxes Dec 1 to 7, $355 to $399; $369.95 on 54 boxes since Nov 20)",
  "Jumbo: 12 packs of 11 with two autographs (three last year), $449.99 at Topps; $700 median on eBay (23 boxes Dec 1 to 7, $685 to $875; $699 on 109 since Nov 2). Mega: six packs of 7, $69.99 at Topps, $97 median on 20 presale sales Dec 1 to 7; one box in hand sold for $77 on Dec 6",
  "First Day Issue jumbo (12 packs of 11, one Molten Mercury autograph /20, two more autographs, two Molten Mercury parallels /13): $2,000 opening and $1,600 close at the Oct 29 Dutch auction, shipped Nov 27; one sealed box sold on eBay for $2,499 on Dec 5",
  "200 cards, USC1 to USC200, 113 of them rookies per Cardsmiths Breaks' count, plus Rookie Debut cards. Murakami USC1, Bazzana USC16, Misiorowski USC15, Anthony USC55, Benge USC100, McGonigle USC150, Wetherholt USC184, Griffin USC200",
  "First singles (Dec 4 to 7, from FDI and retail boxes): Murakami USC1 base $5 (4 sales, $3.99 to $5.99), Griffin USC200 base $9.99 (1), Griffin Wave Refractor $19.99 (1), McGonigle X-Fractor $18.99 (1). No Griffin, McGonigle or Murakami autograph or numbered Refractor has sold; the one FDI Molten Mercury /13 sold is Ceddanne Rafaela at $65"
 ],
 "bars": [["Rookie class", 8.5], ["Hit quality", 5.0], ["Print run", 3.5], ["Price vs. value", 4.0]],
 "deep": {
  "lede": "Written Dec 7, two days before the hobby release, from eBay sold presale box listings and the first singles out of First Day Issue jumbo boxes (shipped Nov 27) and the mega and value boxes that reached retail on Dec 4 to 6. Every price is a median with the sale count in parentheses, or individual sales where fewer than five have sold. The presale market has the hobby box at $370 against $239.99 from Topps, $130 of dealer margin for a box whose one autograph is usually a rookie Lava Lamp or a mid-tier veteran. The checklist is the same class as October's Update Series (Griffin, McGonigle, Murakami, Wetherholt, Bazzana) on Chrome stock, which is what gives these rookies a graded market: Paul Skenes' 2024 Chrome Update USC88 base is a $100 PSA 10 on 38 sales in 90 days, his Refractor $188 on 20. Pack odds were not published as of Dec 7; the lines below use print runs and last year's structure.",
  "sections": [
   {"h": "Tier 1 · The cards worth opening a hobby box for", "items": [
    {"c": "Numbered Refractors of Griffin USC200, McGonigle USC150, Murakami USC1 · Yellow /275 to Red /5, Lava versions of each", "p": "No numbered Refractor of any of the three has sold yet (Dec 7). Comparison: Skenes 2024 Chrome Update USC88 Refractor (unnumbered) $19 raw, $188 PSA 10 on 20 sales",
     "w": "The reason to open Chrome Update rather than Update: the same rookies on Chrome with the full colour ladder, and the first-year Chrome Refractor of a rookie is the card that gets graded. Hobby boxes carry the Prism and Negative Refractors as exclusives; jumbo has the Wave ladder, Delight the Geometric. Prices pending until hobby cases open Dec 9."},
    {"c": "Rookie SSP and All-Star Game SSP variations · 10 cards each, all formats", "p": "No sale read by Dec 7. Rookie SSP subjects: USC1 Murakami, 16 Bazzana, 54, 60, 100 Benge, 134, 150 McGonigle, 176, 184 Wetherholt, 200 Griffin",
     "w": "Ten rookies, so a pull is one of the five that matter half the time. Odds unpublished; last year's Chrome Update variations ran about one per case. Treat as the case-hit tier."},
    {"c": "Image Variations · 25 cards, Green /99 to SuperFractor", "p": "Jacob Misiorowski Image Variation Gold /50 $1,000 (one sale, Dec 7, from an FDI box); Bubba Chandler Image Variation $12.50 (1); Drake Baldwin $5.50 (1)",
     "w": "The $1,000 is one FDI sale of a numbered colour of the set's best pitcher rookie, not a market; the unnumbered base variations of lesser names are $5 to $13. Wait for a Griffin or McGonigle sale before pricing the tier."},
    {"c": "Autographs · 70-card main set (Refractor /499 to SuperFractor), Rookie Lava Lamp (107 names, /225 to /8), Rookie Debut (39), Chrome Legend (34, hobby only), Dual /25, Triple /25, Rookie Debut Patch 1/1", "p": "First sales Dec 2 to 7, all mid-tier: Payton Tolle Rookie Debut Autograph /75 $225 (1) · Jeferson Quero '75 Autograph /199 $25 (1) · Cody Laweryson Aqua /199 $50 (1) · Ryan Weiss Yellow /275 $24 and Green /99 $20 · Cole Wilcox /99 $30 (1) · Will Banfield Gold Geometric /50 $15 (1). No Griffin, McGonigle, Murakami, Wetherholt or Bazzana autograph has sold",
     "w": "One autograph per hobby box, two per jumbo, and the first week of sales says the typical one is a $15 to $50 rookie pitcher on a numbered colour. The chase signers have not surfaced, which usually means redemptions. Budget the hit at $30."},
    {"c": "Case hits: Helix (10 cards, HX-16 to HX-25), Shadow Etch (20, hobby / jumbo / Delight / FDI only), Glass Canvas (20, mega / value only)", "p": "No baseball Helix or Shadow Etch sale read by Dec 7. Helix subjects: Murakami, Bazzana, Wetherholt, McGonigle, Griffin, De La Cruz, Soto, Acuña, Ichiro, Griffey; Shadow Etch adds Judge, Skenes, Witt, Trout, Benge, Stewart, Chandler and the rookies in Gold /50 to Red /5",
     "w": "Cardsmiths Breaks lists these as the case hits with odds unpublished. In 2025-26 Chrome Update Basketball the same inserts sold this fall at $110 (Carter) to $1,000 (Brunson) for Helix and $10 to $178 (the Harper rookie) for Shadow Etch, so expect a Griffin or McGonigle Helix to be the best card in a case and a veteran Shadow Etch to be a $25 card."}
   ]},
   {"h": "Tier 2 · Rookies: which card is the rookie card", "items": [
    {"c": "Konnor Griffin · USC200 RC", "p": "USC200 base $9.99 (1, Dec 5) · Wave Refractor (jumbo) $19.99 (1) · RayWave Refractor (value) $15 (1) · Perspectives insert P-11 $10 to $35 (3) · Diamond Impact DI-30 $13 to $25 (3) · Wrecking Crew WC-42 $5 to $15 (3) · Clutch Gene CC-3 $20 (1)",
     "w": "The last card in the set and the one with the RC logo. His Update US1 paper went $2.29 on day one to $1.50 a month on; the Chrome base will hold more, and the Refractor is the card to grade once the PSA 10 has 25 sales. His 2024 Bowman Draft Chrome 1st is a $124 PSA 10 on 80 sales (Raw-to-Gem board)."},
    {"c": "Kevin McGonigle · USC150 RC", "p": "X-Fractor (mega) $18.99 (1, Dec 5) · Perspectives P-14 $15 median (6 sales, $12 to $22) · Rookie Sensations RS-8 $14 (1). No USC150 base sale read",
     "w": "AL Rookie of the Year (7.1 bWAR). His Perspectives insert is the most-sold rookie card of the product so far, at $15; his 2025 Bowman Chrome Prospects BCP-79 is a $140 PSA 10 on 67 sales and clears the Raw-to-Gem model, which is the template for what his Chrome Update Refractor could do."},
    {"c": "Munetaka Murakami · USC1 RC", "p": "USC1 base $5 (4 sales Dec 4 to 6, $3.99 to $5.99) · Perspectives P-17 $19.99 (6, $15 to $30) · Wrecking Crew WC-26 $10 (2) · Diamond Impact DI-17 $4 to $8 (3) · Past to Present PTP-27 with Frank Thomas $10 to $17 (2) · Vibin V-19 $15 (1)",
     "w": "Card number one in the set, and the only one of the big three with a base sale: $5 on four, twice the Update US350. The card with a graded market is still his 2026 Bowman Red RC Variation ($500 PSA 10 on 19 sales)."},
    {"c": "Travis Bazzana USC16, JJ Wetherholt USC184, Carson Benge USC100, Jacob Misiorowski USC15, Roman Anthony USC55", "p": "Bazzana USC16 base $5 (1), X-Fractor $6 (1), RayWave Rookie Debut USC49 $8 (1) · Wetherholt USC184 base $2 (1), Perspectives P-15 $12.50 to $25 (4), Diamond Impact DI-7 $15 (1) · Benge Perspectives P-16 $15 (1), Diamond Impact $7 (1) · Misiorowski Rookie Debut USC15 $5 (1), Image Variation Gold /50 $1,000 (1) · Anthony Rookie Debut USC55 $5 (1)",
     "w": "Bazzana has three cards in the set (USC16 RC, USC49 and USC119 Rookie Debuts), Wetherholt and Misiorowski two each; check the number before paying a rookie-card price. Base cards are $2 to $5 and will be $2 after the hobby cases."},
    {"c": "Rookie Debut cards · the second card of each rookie, dated to his first game", "p": "Rookie Debuts of Tolle USC178, DeLauter USC54, Caglianone USC60, Jensen USC8, Young USC192, Messick USC151, Painter USC171: $2 to $7 each (one or two sales apiece), Refractors $4 to $7",
     "w": "A real card with the RC logo, priced under the base rookie, same as in Update. Set-filler at these prices."}
   ]},
   {"h": "Tier 3 · Everything else in the box", "items": [
    {"c": "Inserts: Perspectives, Diamond Impact, Wrecking Crew, Clutch Gene, Vibin, Past to Present, Autumn Ascensions, 2026 All-Star Game, Alter Egos, Radiating Rookies", "p": "Perspectives of the top rookies $12 to $30 · Diamond Impact $4 to $25 · Wrecking Crew $5 to $15 · Autumn Ascensions $2 to $5 · Sal Stewart Vibin Refractor V-25 $58 (1) · veterans $2 to $5",
     "w": "The rookie Perspectives are the one insert holding a price in week one; the rest are $2 to $10 cards. Refractor and numbered versions of the inserts (Autumn Ascensions Green /99 up) are where the money is, and none has sold yet."},
    {"c": "Unnumbered parallels by format: Refractor (all), Prism and Negative (hobby), Wave (jumbo), Geometric (Delight), X-Fractor (mega), RayWave, Red White & Blue and Baseball Seams (value)", "p": "Griffin Wave $19.99 (1) · Griffin RayWave Rookie Debut $15 (1) · McGonigle X-Fractor $18.99 (1) · Bazzana X-Fractor $6 (1) · veterans' Refractors, RayWaves and Seams $2 to $5",
     "w": "Each format's exclusive unnumbered Refractor is the usual flip from a retail box; for the top three rookies they are $15 to $20 in week one, for everyone else $2 to $5. The plain Refractor of Griffin or McGonigle has no sale yet, which is the one to watch on Dec 9."},
    {"c": "Base veterans and stars", "p": "Altuve, Happ, Peralta, Hernández base and Refractors $1.25 to $3 (Dec 4 to 6)",
     "w": "Two base cards a pack in hobby, four in a value pack. Worth nothing singly; the 200-card set will be $40 on eBay within a month."}
   ]}
  ],
  "avoid": [
   "Paying $370 for a hobby box that Topps sold for $239.99 at presale (last year's went up $20 on release day). The box is 80 cards with one autograph that the first week of sales says is a $15 to $50 rookie on a numbered colour; the jumbo at $700 for 132 cards and two autographs is the better rip per card, and the mega at $97 (42 cards, no autograph) is the worst.",
   "Buying a First Day Issue box at $2,499 for the Molten Mercury parallels. The one FDI Molten Mercury /13 to sell is Ceddanne Rafaela at $65; the box's premium is the /20 autograph, which has not surfaced for any of the top rookies yet.",
   "Grading the base cards. Skenes' 2024 Chrome Update USC88 base is a $100 PSA 10 on a 46% gem rate, and that is the best case for a Chrome Update base rookie two years on; the Raw-to-Gem board fails it on value at the $39.99 fee. Grade the Refractor or a numbered colour, after 25 PSA 10 sales exist.",
   "Reading the one-sale prices above as settled. The $1,000 Misiorowski Image Variation and the $225 Tolle autograph are single FDI sales from the week before hobby release; they will move, probably down, when 12-box cases open on Dec 9.",
   "Confusing Rookie Debut cards with rookie cards in lots: Bazzana has three cards in the set and Wetherholt and Misiorowski two. The RC logo is on USC16, USC184 and USC15; the Rookie Debuts are the later numbers."
  ],
  "notes": [
   "Formats (Checklist Insider): hobby 20 packs of 4, one autograph, 12 boxes a case, $239.99 presale; jumbo 12 packs of 11, two autographs, 8 boxes a case, $449.99; Breaker Delight one pack of 12 with two autographs, 6 boxes a case; mega six packs of 7 (42 cards), $69.99; value blaster seven packs of 4, $39.99; First Day Issue jumbo 12 packs of 11 with one Molten Mercury autograph /20, two more autographs and two Molten Mercury parallels /13, $1,600 at the Oct 29 Dutch auction close.",
   "Print runs (Checklist Insider): Refractor unnumbered, Yellow /275, Pink /250, Aqua /199, Blue /150, Green /99, Purple /75, 75th Anniversary /75, Gold /50, White /30, Orange /25, Black /10, Red /5, SuperFractor 1/1, each with a Lava version at the same number; Wave (jumbo), Geometric (Delight), RayWave (value) and X-Fractor (mega) ladders from /199 or /150 down. Pack odds not published as of Dec 7.",
   "Autograph sets (Checklist Insider card counts): Autographs 70, Retail Autographs 23, Rookie Autographs 17, Rookie Debut Autographs 39, Rookie Lava Lamp Autographs 107 (/225 to /8), Chrome Legend Autographs 34 (hobby), Radiating Rookies Autographs 13 (hobby), Chromeography 46, Signature Style 43, CupFractor Autographs 11, Dual /25 (28), Triple /25 (20), MLB Rookie Debut Patch Autographs 197 (1/1), 1991 Topps Autographs 40, Autumn Ascension Autographs 25, Chrome Autographs 4 (Harper, Witt, De La Cruz, Guerrero).",
   "Box prices are eBay sold presale listings read Dec 7 (single sealed boxes; multi-box lots, cases, break spots and basketball boxes excluded by title): hobby $369.97 median on 38 sales Dec 1 to 7 ($355 to $399) and $369.95 on 54 since Nov 20; jumbo $699.99 on 23 sales Dec 1 to 7 ($684.95 to $875) and $698.99 on 109 since Nov 2; mega $97 on 20 sales Dec 1 to 7 ($77 to $149.99); three hobby cases $3,878 to $5,200 (Nov 2 to 22). Singles are the first sales from FDI and retail boxes, Dec 2 to 7, counts stated per line; most of the checklist has not sold once.",
   "Topps does not publish a print run. Chrome Update is sold in hobby, jumbo, Delight, mega, value and FDI formats at mass retail; treat every unnumbered card as unlimited. Last year's Chrome Update rookie Refractors (Skenes) hold a graded market two years on, which is the argument for the Refractors over the base.",
   "Still pending: any Griffin, McGonigle or Murakami numbered Refractor, autograph, Helix or Shadow Etch sale, the plain Refractors of all three, and the pack odds. Next refresh after release-day sales on Dec 9 and 10.",
   "Verdict: the strongest rookie class in years on Chrome, in a product printed to meet it. A $239.99 hobby box is a fair rip for a Refractor collector; at $370 it is a pass, and $700 for the two-autograph jumbo is where to open if you must. Buy the singles: the top three rookies' Refractors and numbered colours after the first week of hobby cases, when there are prices to buy against."
  ],
  "src": "Box prices: eBay sold listings, Nov 2 to Dec 7 (presale), medians with counts, single boxes only. Single-card prices: eBay sold listings Dec 2 to 7, individual sales or medians with counts where five or more sold. Topps prices, configuration, print runs and autograph sets: Checklist Insider (page updated Dec 7). Case hits and base checklist: Cardsmiths Breaks. Skenes, Griffin and McGonigle graded comparisons: the Raw-to-Gem board (PSA Auction Prices Realized, Nov 1 to 17). Player context: MLB.com, Baseball America."
 }
}

MARK = '/* topps-chrome-update-2026 */'
entry = ' ' + MARK + json.dumps(REVIEW, ensure_ascii=False, separators=(',', ':')) + ',\n'
if MARK in s:
    s = re.sub(r' ' + re.escape(MARK) + r'.*?\n', lambda m: entry, s, count=1, flags=re.S)
else:
    s = s.replace('var REVIEWS=[\n', 'var REVIEWS=[\n' + entry, 1)
# A short sample preview for the same product, if any, is replaced by this entry.
s = re.sub(r' \{kind:"Preview",n:"2026 Topps Chrome Update Series Baseball",.*?\]\},\n', '', s, count=1, flags=re.S)
open(P, 'w').write(s)
print('ok', len(s))
