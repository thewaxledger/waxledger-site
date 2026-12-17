"""Dec 16, 2026 re-pricing of the deep reviews from eBay sold listings (LH_Sold=1&LH_Complete=1), read Dec 16 about
05:20 to 06:10 UTC in the browser pane (plain navigation to the search page, newest first, 240 results a search, parsed
from li.s-card; the window is the newest 240 sales cut at Dec 1, so busy searches start later than Dec 1 and the dates
stated per line are the sales actually counted). Single sealed boxes only: lots, breaks, cases, spots, bundles, rip-and-ship,
FDI, jumbo, mega, blaster, hanger and pack titles excluded by title. One headline single per product (the first Tier 1 card)
was re-read the same way. eBay served its error page (HTTP 403) after 18 reads, so the reviews not listed here (Select
Basketball's single, Heritage Football, Chrome F1, Update, Series 1 Hockey, Allen & Ginter, Bowman Chrome Sapphire, Bowman
Football) keep their Nov 30 prices; re-run their reads first next time.
Each review gets: the new box figure appended to facts[0], the single appended to its Tier 1 line, a dated note, a line in
src, a lede sentence and the `when` label. Idempotent: skipped when the review already carries the Dec 16 note."""
import json, os, re
P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'src/index.src.html')
s = open(P).read()
READ = ('Re-priced Dec 16 (eBay sold listings read Dec 16, about 05:30 UTC, in the browser pane; single sealed boxes only, '
        'lots, breaks, cases, spots, rip-and-ship, FDI, jumbo, mega, blaster, hanger and pack titles excluded by title; the '
        'single is the first Tier 1 card, read the same way): ')
SRC = '; re-priced Dec 16 from eBay sold listings read Dec 16 in the browser pane (sales Dec 1 to 16 unless a line says otherwise; counts and ranges stated per line)'

def load(slug):
    m = re.search(r'^( /\* ' + re.escape(slug) + r' \*/)(\{.*\})(,?)$', s, re.M)
    assert m, slug
    return m, json.loads(m.group(2))

def save(m, obj):
    global s
    line = m.group(1) + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + m.group(3)
    s = s[:m.start()] + line + s[m.end():]

def apply(slug, when, box, tier, single, note, lede=None, avoid0=None):
    m, r = load(slug)
    if any(n.startswith(READ) for n in r['deep']['notes']):
        print('skip', slug); return
    r['when'] = when
    r['facts'][0] = r['facts'][0].rstrip('.') + '. Dec 16 re-read: ' + box
    if tier:
        sec, item = tier
        it = r['deep']['sections'][sec]['items'][item]
        it['p'] = it['p'].rstrip('.') + '. Dec 16: ' + single
    if lede:
        r['deep']['lede'] = lede + ' ' + r['deep']['lede']
    if avoid0:
        r['deep']['avoid'][0] = avoid0
    r['deep']['notes'].append(READ + note)
    r['deep']['src'] = r['deep']['src'].rstrip('.') + SRC + '.'
    save(m, r)
    print('ok', slug)

apply('topps-chrome-fb-2026', 'Out Nov 18 · prices Dec 16',
      '$485 median on 156 single hobby boxes Dec 1 to 16 ($290 to $575; 117 of the 156 between $470 and $500), $15 under the Nov 30 read and $45 over the $439.99 presale; $480 on the 71 sold Dec 10 to 16',
      (0, 0),
      'plain Refractor #351 $42 median on 44 sales Dec 2 to 15 ($15.50 to $70; the Football Leather, Border, RayWave and Silver Refractors, which share the search, excluded by title), $36.50 on the 11 sold Dec 10 to 15; level with the $41 of Nov 30',
      'hobby box $485 median on 156 sales Dec 1 to 16 ($480 on the 71 sold Dec 10 to 16); Mendoza plain Refractor $42 median on 44 sales Dec 2 to 15. The box has settled: $589.99 on release day, $500 on Nov 30, $485 now, with three in four sales between $470 and $500. The autographs were not re-read.',
      'Re-priced Dec 16: the hobby box is $485 (156 sales Dec 1 to 16), $15 under the Nov 30 read and $105 under release day, and the Mendoza Refractor is $42 (44 sales), unchanged.')

apply('topps-midnight-fb-2026', 'Out Nov 13 · prices Dec 16',
      '$614.50 median on 93 single hobby boxes Dec 1 to 16 ($515 to $675; 47 of the 93 between $599 and $639; a $3,150 multi-box listing excluded), up $65 from the $549.99 of Nov 30 and $75 over the $539.99 Topps price; $629.99 on the 21 sold Dec 10 to 16',
      (0, 0),
      'Mendoza Midnight autographs out of hobby boxes (FDI and Phantom Glow excluded) $877 median on 20 sales Dec 1 to 16 ($399.69 to $2,066.15): Rookie Horizon Signatures Witching Hour $2,066.15 (Dec 16), Tenebrous Traces Equinox $1,500 (Dec 11), on-card /20 $1,399 (Dec 10), Tenebrous Traces /12 $1,300 (Dec 13), Moonrise /25 $1,065.48 (Dec 1), Midnight Oil Marks $1,000 and $854.27 (Dec 8 and 6), Rookie Jersey Auto Equinox $985 (Dec 5), Tenebrous Traces /35 $932 (Dec 6), Winter Solstice /35 $830 (Dec 2); the plain base autograph #21 $525 (Dec 9), Rookie Jersey Autograph RJA-FM $600 (Dec 9), Rookie Horizon Signatures $399.69 and $405 (Dec 5). The five sales Dec 10 to 16 have a $1,399 median',
      'hobby box $614.50 median on 93 sales Dec 1 to 16 ($515 to $675), up from $549.99 on Nov 30 and the only box in this set of reviews that rose in December; Mendoza Midnight autographs $877 median on 20 sales Dec 1 to 16 as listed in Tier 1 ($507 on 18 sales on Nov 30). The box is sold out at Topps, and the cheapest Mendoza autograph ($399.69) is still under the box.',
      'Re-priced Dec 16: the hobby box is $614.50 (93 sales Dec 1 to 16), up $65 since Nov 30 and $75 over Topps, and Mendoza autographs out of hobby boxes are $877 median on 20 sales, with the numbered ones $830 to $2,066.',
      'Paying $630 for a box as a way to get a Mendoza autograph. He is in three autograph sets of 35 to 75 cards each with no odds published; the plain base autograph was $525 on Dec 9 and the Rookie Horizon Signatures $400 to $405 on Dec 5, both under the $614.50 box, while the numbered ones ($830 to $2,066 in December) cost more than three boxes.')

apply('topps-museum-2026', 'Out Nov 11 · prices Dec 16',
      '$550 median on 50 single hobby boxes Dec 1 to 16 ($488.98 to $630; 37 of the 50 between $540 and $565), level with the $553 of Nov 30 and $140 over the $409.99 presale; $554.99 on the 21 sold Dec 10 to 16',
      (0, 1),
      'Griffin Museum autographs $165 median on 13 sales Dec 2 to 16 ($127.50 to $549.99): Archival Autograph /199 $127.50 to $199.99 (5 sales, $165 median), Gold /149 $137.50 and $147.50, /99 $190, Sapphire /50 $170.50, Pink Sapphire $162.50, Amethyst /25 $430.01 (Dec 5), Silver Framed /25 $549.99 (Dec 2); down from $179 on 25 sales Nov 17 to 30',
      'hobby box $550 median on 50 sales Dec 1 to 16 ($488.98 to $630); Griffin autographs $165 median on 13 sales Dec 2 to 16 as listed in Tier 1, the /199 at $165 on five sales from $175 on 13. Anthony, McGonigle and Murakami autographs were not re-read.',
      'Re-priced Dec 16: the hobby box is $550 (50 sales Dec 1 to 16), level with Nov 30, and the Griffin Archival Autograph /199 is $165 (5 sales), $10 lower.')

apply('topps-inception-fb-2026', 'Out Nov 6 · prices Dec 16',
      '$379 median on 90 single hobby boxes Dec 1 to 16 ($200 to $549.99; 62 of the 90 between $365 and $390), up $17 from the $362.50 of Nov 30 and back level with the $379.99 Topps release-day price; $383.50 on the 36 sold Dec 10 to 16',
      (0, 0),
      'plain Rookie Autograph RA-FM (unnumbered, on-card; titles without a colour or number) $567 median on 13 sales Dec 1 to 14 ($372 to $800), the three newest $610, $400 and $431.99 (Dec 12 to 14); every Mendoza Inception autograph together $595 median on 33 sales Dec 1 to 16 ($350 to $1,700: Provenance Rookie Patch Autograph FDI $1,700 on Dec 1, Jumbo Relic Autograph FDI $1,550 on Dec 12, Jumbo Gold Relic Autograph /50 $1,247, RJRA-FM $1,050.99, /150 $950, Jumbo Relic Autograph Aqua $910, Rookie Autograph Variation Blue $870 and Gold $760, /99 $725; the Variation Green $370 to $595 on five sales, Purple $405)',
      'hobby box $379 median on 90 sales Dec 1 to 16 ($383.50 on the 36 sold Dec 10 to 16); Mendoza plain Rookie Autograph $567 median on 13 sales Dec 1 to 14; all Mendoza Inception autographs $595 median on 33 sales. The box has come back to Topps\' price from $17 under it; the plain autograph still costs more than the box, but its three newest sales ($400 to $610) sit closer to it.',
      'Re-priced Dec 16: the hobby box is $379 (90 sales Dec 1 to 16), back to the $379.99 release price, and the plain Mendoza Rookie Autograph is $567 (13 sales Dec 1 to 14), with the newest three $400 to $610.')

apply('topps-flagship-bk-2026-27', 'Out Nov 5 · prices Dec 16',
      '$202.50 median on 157 single hobby boxes Dec 1 to 16 ($100 to $444; 118 of the 157 between $190 and $213), level with the $205 of Nov 30 and $32.50 over the $169.99 presale, but $195 on the 83 sold Dec 10 to 16; jumbo $406 median on 53 single jumbo boxes Dec 1 to 16 ($305 to $495), $400 on the 25 sold Dec 10 to 16',
      (0, 0),
      'base #256 $1.80 median on 107 sales Dec 13 to 16 ($0.99 to $3.29 for the middle half), from $1.47 on Nov 30 (the 240-result read reached back only to Dec 13); Gold /2026 $28 to $42.89 on four sales Dec 14 to 16, Yellow Holo Foil /399 $41 to $79.99 (5), Blue /150 $46 to $80 (3), Green Rainbow Foil /99 $150 (Dec 15), Orange Sandglitter $287 (Dec 16), Gold Sandglitter $350 (Dec 15)',
      'hobby box $202.50 median on 157 sales Dec 1 to 16 and $195 on the 83 sold Dec 10 to 16, so the slide continues at about $5 a week; jumbo $406 on 53; Dybantsa base $1.80 median on 107 sales Dec 13 to 16 and the numbered colours as listed in Tier 1. Peterson, Boozer and the autographs were not re-read.',
      'Re-priced Dec 16: the hobby box is $202.50 (157 sales Dec 1 to 16) and $195 this week, level with Nov 30 and $33 over Topps; the Dybantsa base card is $1.80 (107 sales Dec 13 to 16) and his Gold /2026 $28 to $43.')

apply('cosmic-chrome-2026', 'Out Nov 4 · prices Dec 16',
      '$871.50 median on 81 single hobby boxes Dec 1 to 16 ($495.99 to $1,199.99; a 3-box listing at $2,775 excluded), $28.50 under the $900 of Nov 30 and $381.50 over the $489.99 presale; $877.50 on the 34 sold Dec 10 to 16. The range is two markets: about 25 of the 81 are one or two dealers\' in-hand boxes at $699 to $700, the rest $850 to $1,200',
      (0, 0),
      'base #122 $3.25 median on 11 sales Dec 8 to 16 ($1.25 to $5); Aqua Equinox $23.53 and $23.73 (Dec 14 to 15), Purple Nebula $47 and $51 (Dec 14), Magenta Cosmos $30 (Dec 13), Gold Interstellar /50 $99.95 (Dec 13); Cosmic Chrome Autograph CCA-RAN $153.50 (Dec 15), its Green Space parallel $550 (Dec 15), Extraterrestrial Talent autograph $121 (Dec 15) and Black Refractor $750 (Dec 14), Gold /50 autograph redemption $1,299.99 (Dec 14); all Anthony Cosmic Chrome autographs $220.50 median on 11 sales Dec 8 to 16',
      'hobby box $871.50 median on 81 sales Dec 1 to 16 ($877.50 on the 34 sold Dec 10 to 16), with a $700 dealer tier under the $900 street price; Anthony base $3.25 median on 11 sales, the plain CCA-RAN autograph $153.50 on one sale (from $183 to $230 on four in November), all his autographs $220.50 median on 11. Griffin, McGonigle and Murakami were not re-read.',
      'Re-priced Dec 16: the hobby box is $871.50 (81 sales Dec 1 to 16), $28.50 under Nov 30 with a $700 dealer tier appearing under the $900 street price; the Anthony base is $3.25 and his plain autograph $153.50 (one sale, from $183 to $230 in November).')

apply('donruss-fb-2026', 'Out Oct 28 · prices Dec 16',
      '$252.90 median on 33 single hobby boxes Dec 1 to 16 ($227.50 to $292; 24 of the 33 between $244 and $260), $6 over the $247 of Nov 30 (four sales) and $53 over the $199.95 list; $254.99 on the 13 sold Dec 10 to 16',
      (0, 0),
      'Downtown $220 median on 84 sales Dec 1 to 16 ($22.50 to $799; $175 to $315 for the middle half), $190 on the 37 sold Dec 10 to 16, from $246 on 174 sales Nov 17 to 30. By name: Carr $500 median on 5 ($499.99 to $799), Elway $494.50 on 2, Emmitt Smith $427 on 2, Moss $319 on 5, Urlacher $312.50 on 2, Favre $255 on 7 ($40 to $299.99), Faulk $250 on 3, Kelly $238.75 on 2, Dante Moore $222.50 on 4, Warner $200 on 3, Moon $193.75 on 4, Maiava $154.99 on 5; no Sayin, Underwood, Mensah, Russell or Mateer sale in the 240 newest',
      'hobby box $252.90 median on 33 sales Dec 1 to 16; Downtown $220 median on 84 sales Dec 1 to 16 and $190 on the 37 sold Dec 10 to 16, so the insert keeps sliding (from $500 in release week to $246 on Nov 30 to $220 now) while the box holds. Carr is the only Downtown still at $500.',
      'Re-priced Dec 16: the hobby box is $252.90 (33 sales Dec 1 to 16), $6 over Nov 30, while the Downtown median has slipped again to $220 (84 sales) and $190 this week; Carr\'s is $500 on five sales, the only one still there.')

apply('select-bk-2025-26', 'Out Oct 23 · prices Dec 16 (box only)',
      '$191.50 median on 40 single hobby boxes Dec 2 to 16 ($89.95 to $259; 30 of the 40 between $181.50 and $206.49), level with the $192.50 of Nov 30; $185.50 on the 23 sold Dec 10 to 16',
      None, None,
      'hobby box $191.50 median on 40 sales Dec 2 to 16 ($185.50 on the 23 sold Dec 10 to 16). The Edgecombe autographs were not re-read: eBay answered its error page (HTTP 403) on the next search and for the following 50 minutes, so the Tier 1 figures are still the Nov 30 read.',
      'Re-priced Dec 16 (box only): the hobby box is $191.50 (40 sales Dec 2 to 16), level with Nov 30; the singles keep their Nov 30 prices because eBay blocked the pane before they were re-read.')

open(P, 'w').write(s)
