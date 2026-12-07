"""Dec 6, 2026 first-singles re-pricing of the 2026 Bowman U Signature Football review (out Dec 4) from eBay sold
listings (LH_Sold=1&LH_Complete=1, newest first, 120 to 240 results a search), read Dec 6 about 04:30 UTC in the browser
pane. Hobby box: 'hobby box' search, single sealed boxes only (random-team break spots, lots, cases, mega and pack titles
excluded by title). Singles: '2026 Bowman U Signature auto -box -case -break' (65 results, 55 of them autographs sold
Dec 4 to 6) and '2026 Bowman U Signature Arch Manning auto' (no Manning autograph had sold; base and inserts only).
Idempotent: skipped when the review already carries the Dec 6 note."""
import json, os, re
P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'src/index.src.html')
s = open(P).read()
SLUG = 'bowman-u-signature-fb-2026'
READ = 'First singles, Dec 6 (eBay sold listings read Dec 6, about 04:30 UTC, in the browser pane): '

m = re.search(r'^( /\* ' + re.escape(SLUG) + r' \*/)(\{.*\})(,?)$', s, re.M)
assert m, SLUG
r = json.loads(m.group(2))
if any(n.startswith(READ) for n in r['deep']['notes']):
    print('skip', SLUG); raise SystemExit
r['when'] = 'Out Dec 4 · prices Dec 6'
r['facts'][0] = r['facts'][0].rstrip('.') + '. Dec 6 re-read: $449.99 median on 10 single hobby boxes Dec 3 to 6 ($360 to $479.99; $449.50 on the 8 sold since release), $60 over the $389.99 Topps price and level with presale'
r['facts'][6] = r['facts'][6].replace('No 2026 Signature single has sold yet',
    'First singles (Dec 4 to 6): 55 Signature autographs at a $34.99 median ($3.47 to $575), 20 of them under $20; no Arch Manning autograph had sold by Dec 6, his base #31 is a $7 card (6 sales, $5.99 to $12.99)')
sec = r['deep']['sections']
t1 = sec[0]['items']
t1[0]['p'] = 'No Manning Signature or Chrome Autograph had sold by Dec 6; his base #31 $7 median on 6 sales Dec 4 to 5 ($5.99 to $12.99), Box Scores insert $6.50 to $10 (3). ' + t1[0]['p'].replace('Prices pending. ', '')
t1[1]['p'] = 'Dec 6: CJ Carr Bowman U Signatures BS-CJC $149.99 (one sale, Dec 5); Bryce Underwood Chrome Autograph Green /99 $75 (Dec 5). No Mensah or Moore autograph sale read'
t1[2]['p'] = 'Dec 6: Sam Bradford Heisman Legends Autograph Refractor /10 $399.99 (Dec 5), the one sale read'
sec[1]['items'][0]['p'] = 'Dec 6: Signature Relic Autographs $49.99 to $250 on the first sales (Colandrea /99 $49.99 and $59.99, Kamario Taylor /199 $125 and /25 $250, Mestemaker $140, Vonnahme /25 $75); Colandrea /10 $575 and Ricky Williams Legends Relic $50'
sec[2]['items'][0]['p'] = 'Dec 6: 55 autographs of every kind sold Dec 4 to 6 at a $34.99 median ($3.47 to $575), 20 of them under $20; plain unnumbered Signatures $29.99 median on 7 ($9.99 to $149.99, the $149.99 is Carr). ' + sec[2]['items'][0]['p'].replace('Prices pending. ', '')
sec[2]['items'][1]['p'] = 'Dec 6: Manning base #31 $7 median on 6 sales ($5.99 to $12.99)'
r['deep']['notes'].append(READ + 'single hobby boxes $449.99 median on 10 sales Dec 3 to 6 ($360, $429.99, $439.95, $449, $449.99, $449.99, $449.99, $450, $459.99, $479.99); 55 autographs sold Dec 4 to 6 at a $34.99 median, top: Colandrea Relic Autograph /10 $575, Bradford Heisman Legends Refractor /10 $399.99, Kamario Taylor Relic Autograph /25 $250, Browne Red /5 $200, Carr Signatures $149.99, Mestemaker Relic Autograph $140; 20 of the 55 under $20. No Manning autograph had sold; his base #31 $7 on 6 sales. Two days of sales, so the counts are small; the box median and the Manning autograph get a full read next week.')
r['deep']['src'] = r['deep']['src'].rstrip('.') + '; first singles and release-week boxes re-read Dec 6 from eBay sold listings in the browser pane (sales Dec 3 to 6, counts and ranges stated per line).'
line = m.group(1) + json.dumps(r, ensure_ascii=False, separators=(',', ':')) + m.group(3)
s = s[:m.start()] + line + s[m.end():]
open(P, 'w').write(s)
print('ok', SLUG)
