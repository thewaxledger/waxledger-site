"""Nov 30, 2026 re-pricing of the fifteen deep reviews from eBay sold listings (LH_Sold=1&LH_Complete=1), read Nov 30
about 19:30 to 20:00 UTC in the browser pane (same-origin fetch of the search pages, 240 results per search, newest
first, so the window is the newest 240 sales and starts later than Nov 17 on busy searches; the dates stated per line are
the sales actually counted). Single sealed boxes only: lots, breaks, cases, spots, bundles, FDI, mega, blaster, hanger and
presale titles excluded by title. One headline single per product (the first Tier 1 card) was re-read the same way.
Each review gets: the new box figure appended to facts[0], the single appended to its Tier 1 line, a dated note, a line
in src and the `when` label. Idempotent: skipped when the review already carries the Nov 30 note."""
import json, os, re
P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'src/index.src.html')
s = open(P).read()
READ = ('Re-priced Nov 30 (eBay sold listings read Nov 30, about 19:30 UTC, in the browser pane; single sealed boxes only, '
        'lots, breaks, cases, spots, FDI, mega, blaster, hanger and presale titles excluded by title; the single is the first '
        'Tier 1 card, read the same way): ')
SRC = '; re-priced Nov 30 from eBay sold listings read Nov 30 in the browser pane (sales Nov 17 to 30 unless a line says otherwise; counts and ranges stated per line)'

def load(slug):
    m = re.search(r'^( /\* ' + re.escape(slug) + r' \*/)(\{.*\})(,?)$', s, re.M)
    assert m, slug
    return m, json.loads(m.group(2))

def save(m, obj):
    global s
    line = m.group(1) + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + m.group(3)
    s = s[:m.start()] + line + s[m.end():]

def apply(slug, when, box, tier, single, note, lede=None):
    m, r = load(slug)
    if any(n.startswith(READ) for n in r['deep']['notes']):
        print('skip', slug); return
    r['when'] = when
    r['facts'][0] = r['facts'][0].rstrip('.') + '. Nov 30 re-read: ' + box
    sec, item = tier
    it = r['deep']['sections'][sec]['items'][item]
    it['p'] = it['p'].rstrip('.') + '. Nov 30: ' + single
    if lede:
        r['deep']['lede'] = lede + ' ' + r['deep']['lede']
    r['deep']['notes'].append(READ + note)
    r['deep']['src'] = r['deep']['src'].rstrip('.') + SRC + '.'
    save(m, r)
    print('ok', slug)

apply('topps-chrome-fb-2026', 'Out Nov 18 · prices Nov 30',
      '$500 median on 92 single hobby boxes Nov 20 to 30 ($444 to $600; 77 of the 92 between $470 and $535), down from $589.99 on release day and $60 over the $439.99 presale; jumbo $889 median on 101 single jumbo boxes Nov 17 to 30 ($699 to $1,800; 94 of the 101 between $699 and $1,000; $827 on the 46 sold Nov 24 to 30)',
      (0, 0),
      'plain Refractor $41 median on 30 sales Nov 26 to 30 ($27 to $73), from $65 on release day; Rookie Variation Autograph (unnumbered) $349.99 on Nov 28, the one plain sale read; every Mendoza Chrome autograph together $725 median on 87 sales Nov 18 to 30 ($250 to $7,000: Gold /50 $5,950 to $7,000 on three sales Nov 18 to 28, Orange /25 Geometric $3,400, Red Chromographs /5 $3,350, Gold Geometric /50 $2,524, Green /99 $920 and $1,150, 1st on Print /199 $860)',
      'hobby box $500 median on 92 sales Nov 20 to 30 (sorted range $444 to $600), jumbo $889 median on 101 sales Nov 17 to 30; Mendoza plain Refractor $41 median on 30 sales Nov 26 to 30; Mendoza autographs as listed in Tier 1. The box has given back the release-day premium: $589.99 on Nov 17 to 18, $500 twelve days later.',
      'Re-priced Nov 30: the hobby box is $500 (92 sales Nov 20 to 30), down $90 from release day, the Mendoza Refractor $41 (30 sales), and the plain Mendoza Rookie Variation Autograph has one sale, $349.99 on Nov 28.')

apply('topps-midnight-fb-2026', 'Out Nov 13 · prices Nov 30',
      '$549.99 median on 107 single hobby boxes Nov 17 to 30 ($438 to $800; $546 on the 58 sold Nov 24 to 30), down from $650 in the first two days and $10 over the $539.99 Topps price',
      (0, 0),
      'Mendoza Midnight autographs (hobby, not FDI) $507 median on 18 sales Nov 17 to 29 ($361 to $12,500): the 1/1 on-card autograph $12,500 (Nov 21), Rookie Horizon Signatures Witching Hour /3 $3,050 (Nov 22), Midnight Oil Marks /35 $1,500 (Nov 29) and the unnumbered Midnight Oil Marks $699 (Nov 18), Tenebrous Traces /20 $1,275 and /25 $1,049, Rookie Horizon Signatures /12 $1,228, Winter Solstice /35 $870, Summer Solstice patch autograph /50 $505, the rest $361 to $510 (8 sales)',
      'hobby box $549.99 median on 107 sales Nov 17 to 30 ($438 to $800); Mendoza Midnight autographs $507 median on 18 sales Nov 17 to 29 as listed in Tier 1 (FDI Phantom Glow autographs, read separately: $2,800 on Nov 17 and $1,510 on Nov 26). The box has fallen $100 since release week and now sits $10 over Topps.',
      'Re-priced Nov 30: the hobby box is $549.99 (107 sales Nov 17 to 30), $100 under its first two days, and Mendoza autographs out of hobby boxes run $361 to $1,500 outside the 1/1 and the /3.')

apply('topps-museum-2026', 'Out Nov 11 · prices Nov 30',
      '$553 median on 74 single hobby boxes Nov 17 to 30 ($465 to $800; $555 on the 43 sold Nov 24 to 30), down from $584 in release week and still $143 over the $409.99 presale',
      (0, 1),
      'Griffin Museum autographs $179 median on 25 sales Nov 17 to 30 ($128 to $500): Archival Autograph /199 $128 to $350 (13 sales, $175 median), /149 $180, /99 $200, Gold $162.49 and $171.50, /50 $199.99 to $300 (4), Amethyst /25 $450, Framed Autograph /49 $405 and Silver Ink /25 $499.99',
      'hobby box $553 median on 74 sales Nov 17 to 30 ($465 to $800); Griffin autographs $179 median on 25 sales as listed in Tier 1. Anthony, McGonigle and Murakami autographs were not re-read.',
      'Re-priced Nov 30: the hobby box is $553 (74 sales Nov 17 to 30), $31 under release week, and the Griffin Archival Autograph /199 is $175 (13 sales).')

apply('topps-inception-fb-2026', 'Out Nov 6 · prices Nov 30',
      '$362.50 median on 46 single hobby boxes Nov 18 to 30 ($327 to $600; $365 on the 35 sold Nov 24 to 30), down from $475 in release week and now $17 under the $379.99 Topps release-day price',
      (0, 0),
      'plain Rookie Autograph RA-FM (unnumbered, on-card) $560 median on 15 sales Nov 17 to 28 ($375 to $950); every Mendoza Inception autograph together $712 median on 77 sales Nov 17 to 30 ($200 to $6,127: the 1/1 patch autograph $6,127, Jumbo Relic Autograph /50 $4,000, Rookie Autograph Variation /25 $3,000 and /10 $2,499 twice, Sky /5 $2,152.50, Genesis booklet /15 $1,995, Orange patch autograph /10 $1,525)',
      'hobby box $362.50 median on 46 sales Nov 18 to 30 ($327 to $600); Mendoza plain Rookie Autograph $560 median on 15 sales Nov 17 to 28; all Mendoza Inception autographs $712 median on 77 sales. The box is now under Topps\' price, so the plain Mendoza autograph ($560) costs more than the box ($362.50) for the first time.',
      'Re-priced Nov 30: the hobby box is $362.50 (46 sales Nov 18 to 30), below the $379.99 release price, while the plain Mendoza Rookie Autograph holds at $560 (15 sales Nov 17 to 28).')

apply('topps-flagship-bk-2026-27', 'Out Nov 5 · prices Nov 30',
      '$205 median on 89 single hobby boxes Nov 21 to 30 ($180 to $250 for 85 of them), down from $220 in release week and $35 over the $169.99 presale',
      (0, 0),
      'base #256 $1.47 median on 48 sales Nov 27 to 30 ($0.75 to $5.50), from $2.50 in release week; Gold /2026 $21.50 and $31 (Nov 28 to 29), Gold /50 $202.50 and $227.50 (Nov 28)',
      'hobby box $205 median on 89 sales Nov 21 to 30; Dybantsa base $1.47 median on 48 sales Nov 27 to 30 and the Gold sales listed in Tier 1 (the 240-result read reached back only to Nov 27 for the base card). Peterson, Boozer and the autographs were not re-read.',
      'Re-priced Nov 30: the hobby box is $205 (89 sales Nov 21 to 30), $15 under release week, and the Dybantsa base card is $1.47 (48 sales Nov 27 to 30).')

apply('cosmic-chrome-2026', 'Out Nov 4 · prices Nov 30',
      '$900 median on 77 single hobby boxes Nov 17 to 30 ($699 to $1,200; $900 on the 47 sold Nov 24 to 30), down from $950 in release week and $410 over the $489.99 presale',
      (0, 0),
      'base #122 $3 median on 7 sales Nov 24 to 29 ($2 to $6.99), from $6.50; Cosmic Chrome Autograph CCA-RAN $183 to $230 (4 sales Nov 24 to 28), Autograph Variation Gold /50 $665 and Extraterrestrial Talent autograph Gold /50 $460 (Nov 28 to 29); Constellation Variation $425 (Nov 27)',
      'hobby box $900 median on 77 sales Nov 17 to 30 ($699 to $1,200); Anthony base $3 median on 7 sales and autographs as listed in Tier 1; Murakami, read alongside: base #21 $4.25 median on 57 sales Nov 19 to 29 ($0.99 to $16.50), Planetary Pursuit Sun $168 to $299 (7 sales Nov 24 to 29), Mercury $227.50, Mars $710 (Nov 29), Cosmic Dust $529.99 (Nov 24), Constellation Variation $455 (Nov 26), autograph redemptions $394 (base), $700 (Gold /50) and $1,950 (Orange /25).',
      'Re-priced Nov 30: the hobby box is $900 (77 sales Nov 17 to 30), $50 under release week and still $410 over the presale; the Anthony base is $3 and his autograph $183 to $230 (4 sales).')

apply('donruss-fb-2026', 'Out Oct 28 · prices Nov 30',
      '$247 median on 4 single hobby boxes Nov 28 to 30 ($230 to $253; most hobby-box listings in the window were $1 break auctions, excluded), from $260 on 10 boxes Nov 12 to 14',
      (0, 0),
      'Downtown $246 median on 174 sales Nov 17 to 30 ($2.75 to $800, singles and duals together), down from $500 in the first week; CJ Carr $525 to $800 (3 sales Nov 17 to 25), Darian Mensah $699 and $700 (Nov 18 to 22), Julian Sayin $550 (Nov 25); duals: Barry Sanders / Calvin Johnson $760, Montana / Young $690 and $750, Aikman / Smith $500 to $650 (3), Elway / Manning $550',
      'hobby box $247 median on 4 single sales Nov 28 to 30; Downtown $246 median on 174 sales Nov 17 to 30 with the names listed in Tier 1. Autographs were not re-read.',
      'Re-priced Nov 30: the hobby box is $247 (4 single sales Nov 28 to 30) and the Downtown median has halved to $246 (174 sales Nov 17 to 30), with Carr, Mensah and the retired-star duals still $500 to $800.')

apply('select-bk-2025-26', 'Out Oct 23 · prices Nov 30',
      '$192.50 median on 44 single hobby boxes Nov 17 to 30 ($150 to $259 for 42 of them, two under $100; $194 on the 24 sold Nov 24 to 30), down from $220 and about $120 under the presale',
      (0, 0),
      'Edgecombe autographs $164.50 median on 15 sales Nov 17 to 30 ($101 to $797): Colorgraphs /99 $157.50 and /49 $164.50, Rookie Signatures Blue /49 $130.50 and Red /99 $185, Rookie Patch Autograph /99 $199.99, Red /75 $202.50 and Tie-Dye /25 $217.50, One and One /25 $224.50, Spectris Green FOTL patch autograph /5 $405, Colorgraphs Spectris Gold FOTL 1/1 $797; Edgecombe / Fears Pairings $148.50 and $157.50',
      'hobby box $192.50 median on 44 sales Nov 17 to 30; Edgecombe autographs $164.50 median on 15 sales as listed in Tier 1. The other rookies were not re-read.',
      'Re-priced Nov 30: the hobby box is $192.50 (44 sales Nov 17 to 30), $27.50 under the Nov 9 read, and Edgecombe autographs are $164.50 median on 15 sales.')

apply('topps-heritage-fb-2026', 'Out Oct 21 · prices Nov 30',
      '$130 median on 66 single hobby boxes Nov 17 to 30 ($109 to $200 for 64 of them, one at $521; $128 on the 38 sold Nov 24 to 30), down from $150 and level with the $129.99 Topps price',
      (0, 0),
      'plain Chrome #272 $13.26 median on 37 sales Nov 17 to 30 ($4 to $20), from $10 to $13; Chrome Refractor $39.50 median on 14 sales Nov 17 to 29 ($3.25 to $60), level with $30 to $40',
      'hobby box $130 median on 66 sales Nov 17 to 30; Mendoza Chrome #272 $13.26 median on 37 sales, Chrome Refractor $39.50 median on 14. Paper #272 and the autographs were not re-read.',
      'Re-priced Nov 30: the hobby box is $130 (66 sales Nov 17 to 30), level with Topps\' price, and the Mendoza Chrome #272 is $13.26 (37 sales).')

apply('topps-chrome-f1-2026', 'Out Oct 15 · prices Nov 30',
      '$569 median on 28 single hobby boxes Nov 17 to 30 ($510 to $725; $562.50 on the 18 sold Nov 24 to 30), down from $630 and $90 over the $479.99 release-day price',
      (0, 1),
      '#12 base $2.63 median on 24 sales Nov 22 to 28 ($0.99 to $10.50; two outliers at $20 and $39 were a two-card lot and a LogoFractor), Refractor $5.50 median on 15 sales Nov 22 to 30 ($0.99 to $12.44); autographs: Green /99 $272 (Nov 28), Orange Checker Flag /25 $455, Vuelta 1 Orange /25 $560, Orange RayWave /25 $750 (Nov 22 to 23), Red /5 $9,000 (Nov 28)',
      'hobby box $569 median on 28 sales Nov 17 to 30 ($510 to $725); Lindblad base, Refractor and autographs as listed in Tier 1. Autographs of the title contenders were not re-read.',
      'Re-priced Nov 30: the hobby box is $569 (28 sales Nov 17 to 30), $61 under the Nov 16 read; the Lindblad base is $2.63 and his Refractor $5.50.')

apply('topps-update-2026', 'Out Oct 14 · prices Nov 30',
      '$140 median on 89 single hobby boxes Nov 17 to 30 ($122.50 to $250; $140 on the 58 sold Nov 24 to 30), down from $158 to $160 and $30 over the $109.99 presale',
      (0, 0),
      'no Griffin 1952 Rookie Variation sale in the Nov 17 to 30 read (his other short prints did sell: Player Number Variation $1,000 on Nov 17, Golden Mirror $999 on Nov 18, All Kings $967.75 on Nov 23, True Photo Variation $202.50 and $335 on Nov 22 and 29, Szczur Art Card $389 and $450, Wood Grain /25 $350 and $370, Canvas /50 $199.99)',
      'hobby box $140 median on 89 sales Nov 17 to 30 ($122.50 to $250); Griffin short prints as listed in Tier 1 (no 1952 Rookie Variation sale in the window). Golden Mirrors beyond Griffin and the autographs were not re-read.',
      'Re-priced Nov 30: the hobby box is $140 (89 sales Nov 17 to 30), $18 to $20 under mid-November; no Griffin 1952 Rookie Variation sold in the window, while his other short prints went $200 to $1,000.')

apply('ud-series-1-hockey-2026', 'Out Oct 7 · prices Nov 30',
      '$134.50 median on 14 single hobby boxes Nov 17 to 30 ($122 to $153; $135 on the 7 sold Nov 24 to 30), level with $138 a month earlier',
      (0, 0),
      'base $31.59 median on 129 sales Nov 19 to 30 ($10 to $102; 103 of the 129 between $20 and $36), down from $95 in release week (the Martone / Frondell Young Guns checklist #250, $0.35 to $4.50, is excluded)',
      'hobby box $134.50 median on 14 sales Nov 17 to 30 ($122 to $153); Martone Young Guns base $31.59 median on 129 sales Nov 19 to 30. Hagens and the other Young Guns were not re-read.',
      'Re-priced Nov 30: the hobby box is $134.50 (14 sales Nov 17 to 30), level with a month ago, while the Martone Young Guns base has fallen from $95 in release week to $31.59 (129 sales Nov 19 to 30).')

apply('allen-ginter-2026', 'Out Oct 7 · prices Nov 30',
      '$186.50 median on 33 single hobby boxes Nov 25 to 29 ($152.50 to $270; the Allen & Ginter X boxes that share the search, $285 to $300, are excluded), down from $198 and $47 over the $139.99 release price',
      (0, 0),
      'unripped Rip Cards /199 $20.50 median on 87 sales Nov 17 to 30 ($1.25 to $250; 49 of the 87 under $30), down from $175 in release week; the top of the window is rookies and legends: Chase Burns stained-glass mini $250, Payton Tolle $250, Murakami $229.25 (Nov 29), Misiorowski $203.50, Carson Benge $200, Caglianone $149.99, Koufax $149.99, Cristopher Sanchez $149.99, Duran $140, Turang $126.28',
      'hobby box $186.50 median on 33 sales Nov 25 to 29; Rip Cards $20.50 median on 87 sales Nov 17 to 30 with the top sales listed in Tier 1 (the median is now dominated by common-player rips at $5 to $20). Double Rips, the framed mini autographs and the rookies were not re-read.',
      'Re-priced Nov 30: the hobby box is $186.50 (33 sales Nov 25 to 29) and the Rip Card median has fallen from $175 in release week to $20.50 (87 sales Nov 17 to 30), with only rookie and legend rips still at $125 to $250.')

apply('bowman-chrome-sapphire-2026', 'Out Oct 7 · prices Nov 30',
      'two single boxes sold Nov 17 to 18, $1,050 and $1,076.09, none Nov 19 to 30 (from $1,405 median on 13 boxes Oct 12 to 29)',
      (0, 0),
      'Chrome Sapphire base #1 $17.25 median on 22 sales Nov 17 to 28 ($5.50 to $29, one at $71), from $20 on 44 sales Oct 13 to Nov 1; no numbered Griffin Chrome Sapphire parallel sale in the window',
      'box $1,050 and $1,076.09 (Nov 17 to 18, the only two single-box sales Nov 17 to 30); Griffin base #1 $17.25 median on 22 sales Nov 17 to 28. Ohtani and the colour ladder were not re-read.',
      'Re-priced Nov 30: only two boxes sold in two weeks ($1,050 and $1,076.09, Nov 17 to 18, down from $1,405 in October) and the Griffin base is $17.25 (22 sales Nov 17 to 28).')

apply('bowman-fb-2026', 'Out Sep 30 · prices Nov 30',
      '$310 median on 42 single hobby boxes Nov 17 to 30 ($275 to $580; 37 of the 42 between $275 and $360), level with $318 in mid-November and level with the $309.99 Fanatics price',
      (0, 0),
      'base BCPA-AMA (redemptions included) $299.95 median on 5 sales Nov 17 to 22 ($150 to $399.99), from $770 in the first ten days; Refractor /499 $279.99 to $329.99 (3 sales Nov 19 to 26), from $860; numbered: True Blue /150 $575, Green Reptilian /99 $600 and $649.99, Gold Mojo /50 $560 and $950, Black Refractor $675 to $775 (3), Orange /25 $1,675 and $2,500, True Gold $2,995, True Black /10 $9,499 (Nov 21)',
      'hobby box $310 median on 42 sales Nov 17 to 30; Manning Chrome Prospect Autograph base $299.95 median on 5 sales Nov 17 to 22, Refractor /499 $280 to $330 on 3, numbered colours as listed in Tier 1. The non-autograph ALT-1 and the NFL rookies were not re-read.',
      'Re-priced Nov 30: the hobby box is $310 (42 sales Nov 17 to 30), level with the Fanatics price, and the Manning base autograph is $299.95 (5 sales Nov 17 to 22), down from $770 at release.')

open(P, 'w').write(s)
print('done')
