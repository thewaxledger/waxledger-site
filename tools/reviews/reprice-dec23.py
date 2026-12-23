"""Dec 23, 2026 re-pricing of the nine deep reviews whose prices were 14 or more days old (seven at Nov 30, Bowman U
Signature at Dec 6, Chrome Update at Dec 9), from eBay sold listings (LH_Sold=1&LH_Complete=1) read Dec 23 about 06:50
to 07:40 UTC in the browser pane (plain navigation to the search page, newest first, 240 results a search, parsed from
li.s-card; the window is the newest 240 sales cut at Dec 1, so busy searches start later than Dec 1 and the dates stated
per line are the sales actually counted). Single sealed boxes only: lots, breaks, cases, spots, bundles, rip-and-ship,
FDI, jumbo, mega, blaster, hanger, pack, 2025 and Sapphire titles excluded by title. One headline single per product
(the first Tier 1 card) was re-read the same way; Chrome F1's Tier 1 line is the title-contender autographs and was
not re-read. 22 eBay reads in all, no 403. Raw rows are in the pane's localStorage wlRepriceDec23 on ebay.com.
Each review gets: the new box figure appended to facts[0], the single appended to its Tier 1 line, a dated note, a line
in src, a lede sentence and the `when` label. Idempotent: skipped when the review already carries the Dec 23 note."""
import json, os, re
P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'src/index.src.html')
s = open(P).read()
READ = ('Re-priced Dec 23 (eBay sold listings read Dec 23, about 07:00 UTC, in the browser pane; single sealed boxes only, '
        'lots, breaks, cases, spots, rip-and-ship, FDI, jumbo, mega, blaster, hanger, pack and 2025 titles excluded by title; '
        'the single is the first Tier 1 card, read the same way): ')
SRC = '; re-priced Dec 23 from eBay sold listings read Dec 23 in the browser pane (sales Dec 1 to 22 unless a line says otherwise; counts and ranges stated per line)'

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
    r['facts'][0] = r['facts'][0].rstrip('.') + '. Dec 23 re-read: ' + box
    if tier:
        sec, item = tier
        it = r['deep']['sections'][sec]['items'][item]
        it['p'] = it['p'].rstrip('.') + '. Dec 23: ' + single
    if lede:
        r['deep']['lede'] = lede + ' ' + r['deep']['lede']
    r['deep']['notes'].append(READ + note)
    r['deep']['src'] = r['deep']['src'].rstrip('.') + SRC + '.'
    save(m, r)
    print('ok', slug)

apply('topps-heritage-fb-2026', 'Out Oct 21 · prices Dec 23',
      '$117.50 median on 88 single hobby boxes Dec 8 to 22 (87 of them Dec 16 to 22, as far back as the 240-result page reached; $97.01 to $179.99, 44 of the 88 between $110.50 and $124.48), $117.50 on the 73 sold Dec 17 to 22; down from $130 on Nov 30 and now $12.49 under the $129.99 Topps price',
      (0, 0),
      'plain Chrome #272 $14 median on 76 sales Dec 1 to 22 ($1.65 to $24.99; 38 of the 76 between $11 and $15), $13.50 on the 17 sold Dec 17 to 22, level with the $13.26 of Nov 30; Chrome Refractor $37.50 median on 22 sales Dec 1 to 22 ($5 to $72), $30 on the 8 sold Dec 17 to 22, from $39.50',
      'hobby box $117.50 median on 88 sales Dec 8 to 22 ($117.50 on the 73 sold Dec 17 to 22); Mendoza plain Chrome #272 $14 median on 76 sales, Chrome Refractor $37.50 on 22. The box has gone through Topps\' price: $150 in early November, $130 on Nov 30, $117.50 now, with half the sales between $110 and $125. The autographs were not re-read.',
      'Re-priced Dec 23: the hobby box is $117.50 (88 sales Dec 8 to 22), $12.50 under Topps\' $129.99 and down from $130 on Nov 30; the Mendoza Chrome #272 is $14 (76 sales) and the Refractor $37.50 (22), both level.')

apply('topps-chrome-f1-2026', 'Out Oct 15 · prices Dec 23',
      '$524.99 median on 27 single hobby boxes Dec 2 to 22 ($455 to $750; 14 of the 27 between $510 and $565), $523.50 on the 8 sold Dec 17 to 22; down $44 from the $569 of Nov 30 and $45 over the $479.99 release-day price',
      None, None,
      'hobby box $524.99 median on 27 sales Dec 2 to 22 ($455 to $750), from $569 on Nov 30, $630 in mid-November and $850 at release. The autographs in Tier 1 were not re-read.',
      'Re-priced Dec 23: the hobby box is $524.99 (27 sales Dec 2 to 22), $44 under the Nov 30 read and $45 over the $479.99 release-day price; the slide from $850 at release has slowed to about $45 a fortnight.')

apply('topps-update-2026', 'Out Oct 14 · prices Dec 23',
      '$155 median on 38 single hobby boxes Dec 15 to 22 (as far back as the 240-result page reached; $129.99 to $249.99, 19 of the 38 between $148 and $160), $155 on the 27 sold Dec 17 to 22; up $15 from the $140 of Nov 30 and $45 over the $109.99 presale',
      (0, 0),
      'Griffin 1952 Rookie Variation US1 $300.66 (Dec 4) and $600 (Dec 13), the first two sales read since release week; McGonigle US7 $350 to $399.99 (3 sales Dec 9 to 19), Bazzana US175 $128.88 and $135.50 (Dec 12 to 17), Hao-Yu Lee US111 $145 and $149.99 (Dec 4), the rest of the set $35 to $80',
      'hobby box $155 median on 38 sales Dec 15 to 22 ($155 on the 27 sold Dec 17 to 22), up from $140 on Nov 30 and back to the $158 to $160 of mid-November; Griffin 1952 Rookie Variation $300.66 and $600 (2 sales Dec 4 and 13) as listed in Tier 1. The other short prints were not re-read.',
      'Re-priced Dec 23: the hobby box is $155 (38 sales Dec 15 to 22), up $15 from Nov 30 and back where it was in mid-November, and the Griffin 1952 Rookie Variation has sold twice in December, $300.66 and $600.')

apply('ud-series-1-hockey-2026', 'Out Oct 7 · prices Dec 23',
      '$109.96 median on 36 single hobby boxes Dec 3 to 22 ($81.20 to $149.99; 18 of the 36 between $101.41 and $123.02), $110.46 on the 12 sold Dec 17 to 22; down $24.54 (18%) from the $134.50 of Nov 30 and the first read under $130 since release',
      (0, 0),
      'base Young Guns #209 $28.26 median on 199 sales Dec 2 to 22 ($11.15 to $303; 100 of the 199 between $24.39 and $32.50; a few Holiday Green parallels that share the search, $53 to $85, are inside the count), $25.28 on the 60 sold Dec 17 to 22; from $31.59 on Nov 30 and $95 in release week',
      'hobby box $109.96 median on 36 sales Dec 3 to 22 ($110.46 on the 12 sold Dec 17 to 22), down 18% from $134.50 on Nov 30; Martone Young Guns #209 base $28.26 median on 199 sales Dec 2 to 22, from $31.59. The box is $40 under its release-week $150 and the Martone base a third of its release-week price; the retail tins and blasters that followed on Oct 21 are the likely reason.',
      'Re-priced Dec 23: the hobby box is $109.96 (36 sales Dec 3 to 22), down 18% from Nov 30 and the first read under $130, and the Martone Young Guns base is $28.26 (199 sales), $3 lower.')

apply('allen-ginter-2026', 'Out Oct 7 · prices Dec 23',
      '$194.99 median on 15 single hobby boxes Dec 19 to 22 ($154.50 to $259.99; the 240-result page was mostly break spots and reached back only to Dec 19), up $8.49 from the $186.50 of Nov 30 and $55 over the $139.99 release price',
      (0, 0),
      'unripped Rip Cards /199 $115 median on 97 sales Dec 3 to 22 ($1 to $375; only 7 of the 97 under $30). This read is not comparable with Nov 30\'s $20.50 on 87: the newest 240 results of a "rip card" search were the named rookies and legends (Ohtani $375, Griffey $299.99, Stewart $299.99 and $250, Murakami $299, Misiorowski $280 and $249.99, Yesavage $200), and the $1 to $30 commons that made up most of the Nov 30 count did not reach the page',
      'hobby box $194.99 median on 15 sales Dec 19 to 22, from $186.50 on Nov 30 and $198 to $201 in October; unripped Rip Cards /199 $115 median on 97 sales Dec 3 to 22 in a search that surfaced the rookies and legends rather than the commons (not comparable with the Nov 30 $20.50; see Tier 1). The box has held $185 to $200 for ten weeks.',
      'Re-priced Dec 23: the hobby box is $194.99 (15 sales Dec 19 to 22), $8 up on Nov 30 and $55 over release; the unripped Rip Cards of the rookies and legends are $200 to $375 (Ohtani $375, Griffey $300, Stewart, Murakami and Misiorowski $250 to $300), while the commons stay under $30.')

apply('bowman-chrome-sapphire-2026', 'Out Oct 7 · prices Dec 23',
      'two single boxes sold Dec 1 to 22, $909 (Dec 7) and $1,400 (Dec 19), none other; from $1,050 and $1,076.09 on Nov 17 to 18 and $1,405 median on 13 boxes Oct 12 to 29. Sealed supply is a box or two a fortnight',
      (0, 0),
      'Chrome Sapphire base #1 $15.50 median on 27 sales Dec 1 to 22 ($6 to $27.87), $20 on the 9 sold Dec 17 to 22; from $17.25 on Nov 30 and $20 in October; Image Variation $94.99 to $96 (3 sales Dec 1 to 22). Still no numbered Griffin Chrome Sapphire parallel sale in the window',
      'box $909 (Dec 7) and $1,400 (Dec 19), the only two single-box sales Dec 1 to 22; Griffin Chrome Sapphire base #1 $15.50 median on 27 sales Dec 1 to 22 ($20 on the 9 sold Dec 17 to 22), Image Variation $95 to $96 on three. Two sales a month is too few for a box median; the single is the readable price.',
      'Re-priced Dec 23: two boxes sold in three weeks, $909 and $1,400, so there is no box median to report; the Griffin Chrome Sapphire base is $15.50 (27 sales), from $17.25, with the nine newest at $20.')

apply('bowman-fb-2026', 'Out Sep 30 · prices Dec 23',
      '$300 median on 13 single hobby boxes Dec 15 to 22 (as far back as the 240-result page reached; $282 to $324.99), $300 on the 12 sold Dec 17 to 22; from $310 on Nov 30 and now $9.99 under the $309.99 Fanatics price',
      (0, 0),
      'plain Chrome Prospect Autograph BCPA-AMA (redemptions included, titles with no colour or number) $214.99 median on 7 sales Dec 2 to 20 ($177.50 to $254.99), the two newest $193.50 (Dec 16) and $177.50 (Dec 20); from $299.95 on 5 sales Nov 17 to 22 and $770 in the first ten days. Numbered: Gold Mojo /50 $1,000 (Dec 14), True Gold /50 $999.99 (Dec 8) and $815 (Dec 20), Refractor /499 $298 (Dec 17), Green Reptilian /99 $282 (Dec 3), Blue Refractor $255 (Dec 7)',
      'hobby box $300 median on 13 sales Dec 15 to 22 ($300 on the 12 sold Dec 17 to 22), from $310 on Nov 30 and $389 in the first ten days, now under the Fanatics price; Manning plain Chrome Prospect Autograph $214.99 median on 7 sales Dec 2 to 20 as listed in Tier 1, down $85 from Nov 30 and a quarter of its first-ten-days price, with the Gold /50s at $815 to $1,000.',
      'Re-priced Dec 23: the hobby box is $300 (13 sales Dec 15 to 22), $10 under Fanatics for the first time, and the plain Manning Chrome Prospect Autograph is $214.99 (7 sales Dec 2 to 20), down from $299.95 on Nov 30 and $770 in October, with the newest two at $177.50 and $193.50.')

apply('bowman-u-signature-fb-2026', 'Out Dec 4 · prices Dec 23',
      '$394.99 median on 33 single hobby boxes Dec 2 to 22 ($313 to $549.99; 17 of the 33 between $383.19 and $424.99), $384.99 on the 13 sold Dec 17 to 22; down $55 from the $449.99 of Dec 6 and now $5 over the $389.99 Topps price',
      (0, 0),
      'the first Manning Bowman U Signature autographs: Chrome Autograph BCA-AM, plain (five of the seven unscratched redemptions) $179.99 median on 7 sales Dec 9 to 20 ($142.50 to $350: $350 on-card redemption Dec 18, $221.50 Dec 19, $202.50 Dec 9, $179.99 Dec 17, $177.50 Dec 20, $144.50 Dec 13, $142.50 Dec 11); colours Gold Refractor /50 $355 (Dec 7) and $300 (Dec 18, redemption), Blue Refractor /150 $197.50 to $250 (3 sales Dec 19 to 20), Pink /75 $157 (Dec 10) and $239.50 (Dec 19), Green /99 $202.50 (Dec 13), Chrome Variation /99 $230.27 (Dec 21); his base #31 $5 to $7 and Box Scores insert $3.81 to $6.23 (Dec 17 to 22). Comp: his Bowman U Best autograph was about $205 on 46 sales Nov 9 to Dec 3',
      'hobby box $394.99 median on 33 sales Dec 2 to 22 ($384.99 on the 13 sold Dec 17 to 22), from $449.99 on Dec 6, now level with Topps; Manning Chrome Autograph BCA-AM plain $179.99 median on 7 sales Dec 9 to 20, colours $157 to $355, as listed in Tier 1. The box gave back its $60 presale premium inside three weeks, and the Manning autograph opened $25 under his Bowman U Best autograph of November.',
      'Re-priced Dec 23: the hobby box is $394.99 (33 sales Dec 2 to 22), $55 under the Dec 6 read and level with Topps\' $389.99, and the first Manning Chrome Autographs have sold: $179.99 median on 7 plain ones (mostly redemptions), $157 to $355 for the colours.')

apply('topps-chrome-update-2026', 'Out Dec 9 · prices Dec 23',
      '$374.99 median on 135 single hobby boxes Dec 10 to 22 ($339.99 to $439.97 for 132 of them; three multi-box listings at $649.99 to $1,399 slipped the title filter and do not move the median; 68 of the 135 between $365 and $380), $370 on the 50 sold Dec 17 to 22; down $15 from the $389.99 of release day and $125 over the $249.99 Topps release-day price',
      (0, 0),
      'Griffin USC200 Refractors: the unnumbered ones (plain, RayWave, Geometric and Seams share the search) $5 median on 96 sales Dec 9 to 22 ($0.99 to $15.50), $4.25 on the 45 sold Dec 17 to 22, from $7 to $10.50 on release day; numbered White /30 $350 (Dec 12) and $311 (Dec 10), Green /99 $238.50 (Dec 15) and $49 (Dec 22), Gold Ray Wave /50 $99 (Dec 21), Blue /150 $47.49 (Dec 21), Aqua /199 $31 (Dec 21), Yellow /275 $31 (Dec 19), Pink /250 $8.99 to $19.99 (3 sales Dec 13 to 14); the Gold /50 was $275 on Dec 9. No McGonigle or Murakami numbered Refractor was re-read',
      'hobby box $374.99 median on 135 sales Dec 10 to 22 ($370 on the 50 sold Dec 17 to 22), from $389.99 on release day and $370 in presale: the box has held its presale price for three weeks; Griffin USC200 unnumbered Refractors $5 median on 96 sales Dec 9 to 22, numbered colours as listed in Tier 1 (White /30 $311 to $350, Green /99 $49 to $238.50).',
      'Re-priced Dec 23: the hobby box is $374.99 (135 sales Dec 10 to 22), $15 under release day and back to its presale price, and the Griffin USC200 unnumbered Refractor is a $5 card on 96 sales, with the White /30 at $311 to $350 and a Green /99 at $49 and $238.50.')

open(P, 'w').write(s)
print('done')
