"""Dec 29, 2026 re-pricing: the Hoops review (prices Dec 11, 18 days old) and the Black & White Baseball review (Dec 24,
presale boxes only, singles pending), from eBay sold listings (LH_Sold=1&LH_Complete=1) read Dec 29 about 06:20 to
06:40 UTC in the browser pane (plain navigation to the search page, newest first, 240 results a search, parsed from
li.s-card; six reads, no 403). Single sealed boxes only: lots, breaks, cases, spots, rip-and-ship, mega, blaster, hanger,
pack, jumbo and Flagship titles excluded by title. Idempotent: skipped when the review already carries the Dec 29 note."""
import json, os, re
P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'src/index.src.html')
s = open(P).read()
READ = ('Re-priced Dec 29 (eBay sold listings read Dec 29, about 06:30 UTC, in the browser pane; single sealed boxes only, '
        'lots, breaks, cases, spots, rip-and-ship, mega, blaster, hanger, pack and jumbo titles excluded by title): ')
SRC = '; re-priced Dec 29 from eBay sold listings read Dec 29 in the browser pane (counts and date ranges stated per line)'

def load(slug):
    m = re.search(r'^( /\* ' + re.escape(slug) + r' \*/)(\{.*\})(,?)$', s, re.M)
    assert m, slug
    return m, json.loads(m.group(2))

def save(m, obj):
    global s
    line = m.group(1) + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + m.group(3)
    s = s[:m.start()] + line + s[m.end():]

def apply(slug, when, fact_adds, tier_adds, note, lede=None):
    m, r = load(slug)
    if any(n.startswith(READ) for n in r['deep']['notes']):
        print('skip', slug); return
    r['when'] = when
    for i, add in fact_adds:
        r['facts'][i] = r['facts'][i].rstrip('.') + '. Dec 29 re-read: ' + add
    for (sec, item), add in tier_adds:
        it = r['deep']['sections'][sec]['items'][item]
        it['p'] = it['p'].rstrip('.') + '. Dec 29: ' + add
    if lede:
        r['deep']['lede'] = lede + ' ' + r['deep']['lede']
    r['deep']['notes'].append(READ + note)
    r['deep']['src'] = r['deep']['src'].rstrip('.') + SRC + '.'
    save(m, r)
    print('ok', slug)

apply('topps-hoops-bk-2026-27', 'Out Dec 10 · prices Dec 29',
      [(0, '$189.99 median on 31 single sealed hobby boxes sold Dec 23 to 28 ($169.99 to $299.99; 24 of the 31 between $180 and $195; a 32nd at $1,400 left out as a mis-titled case), $12.50 under the Dec 11 read and $10 under the $199.99 Topps release-day price; hobby cases $2,299 to $2,299.99 (two sales Dec 28, $191.60 a box)'),
       (5, 'Dybantsa #211 base $2 median on 80 sales Dec 9 to 28 ($0.89 to $11.99; half between $1.75 and $2.99), down from $3.99 on 14 sales in the first three days. Rookie autographs Dec 26 to 28 (newest 240 results of a Rookie Signatures search): Dybantsa Rookie Signatures HRS-AD $236.50 and $230, his Purple Pixel Burst /99 $299.99, his Base Hoops Signatures Rookies BHSR-AD $281 and Purple /99 $227.50; Peterson HRS-DP $95, BHSR-DP $133.50 and $102.50, Purple /99 $185.50 and $224.99, Light Burst Orange /25 $300; Boozer HRS-CB $130.50, Gold /50 $294, Black /10 $403; Wilson HRS-CW $230 and $299 (/99), $200 (/75), BHSR-CW $127.50 to $225 on five; a Wilson and Boozer dual Pixel Black /10 $1,113')],
      [((0, 0), 'the first Dybantsa Rookie Signatures sales: HRS-AD $236.50 and $230 (Dec 26), Purple Pixel Burst /99 $299.99 (Dec 27); his Base Hoops Signatures Rookies BHSR-AD $281 (Dec 28). Peterson HRS-DP $95 (Dec 26), Boozer HRS-CB $130.50 (Dec 27), Wilson HRS-CW $230 (Dec 27), his /99 $299 and /75 $200. Dybantsa\'s on-card Hoops rookie autograph opened at a quarter of Flagg\'s $958 last year')],
      'hobby box $189.99 median on 31 sales Dec 23 to 28, from $202.49 on Dec 11 and $220 at presale, now $10 under Topps; Dybantsa #211 base $2 on 80 sales (from $3.99); his Rookie Signatures HRS-AD $230 to $236.50 on two sales, Purple /99 $299.99, against Wilson\'s HRS-CW at $230 and Peterson\'s at $95. The autograph table in Tier 1 is a sample from the newest 240 results of one search, not a full read of the set.',
      'Re-priced Dec 29: the hobby box is $189.99 (31 sales Dec 23 to 28), $10 under Topps\' $199.99 and down from $202.49 on Dec 11; Dybantsa\'s base #211 is a $2 card (80 sales) and his on-card Rookie Signatures autograph has opened at $230 to $236.50 (two sales), with the Purple /99 at $299.99.')

apply('topps-black-white-2026', 'Out Dec 23 · prices Dec 29 (first singles)',
      [(0, '$802.50 median on 20 single sealed hobby boxes sold Dec 24 to 28 ($699.60 to $950; seven of the 20 at $699.60 to $699.84 from one seller, nine at $849.99 to $950), up $52.50 on the $749.99 presale median and 2.2 times Topps\' $359.99'),
       (1, 'Hobby Lite $249 median on 25 single boxes sold Dec 21 to 28 ($224 to $299; 19 of the 25 between $237 and $265), up $22 on the $227 presale median and 3.1 times Topps\' $79.99')],
      [((0, 0), 'first sales from opened boxes: #63 base $31 median on 8 sales Dec 25 to 28 ($20 to $49.99); Negative /75 $275 (Dec 28), Yellow /75 $75 (Dec 24); Frame Rate FR-6 $79.99, $40 and $30 (Dec 25 to 28); Developmental DV-10 $35.99 (Dec 25). No SP-63, SSP-63 or autograph sale read yet'),
       ((2, 0), 'Murakami #63 $31 median on 8 sales Dec 25 to 28 ($20 to $49.99), the first base sales of the set read'),
       ((2, 2), '$249 median on 25 single boxes Dec 21 to 28 ($224 to $299), from $227 at presale')],
      'hobby box $802.50 median on 20 sales Dec 24 to 28 (from $749.99 on 43 presale sales), Hobby Lite $249 on 25 (from $227 on 50); first singles from opened boxes: Murakami #63 base $31 on 8 sales, his Negative /75 $275, Yellow /75 $75, Frame Rate FR-6 $30 to $79.99 on three, Developmental DV-10 $35.99. Only the Murakami search was read for singles; the Ohtani, Judge and Griffey cards, the SPs and the autographs have not been read.',
      'Re-priced Dec 29, five days after release: the hobby box is $802.50 (20 sales Dec 24 to 28), up from $749.99 at presale, the Hobby Lite $249 (25 sales), and the first singles are in: Murakami #63 base $31 median on 8 sales, his Negative /75 $275 and Frame Rate $30 to $79.99.')

open(P, 'w').write(s)
