"""Dec 9, 2026 release-day re-pricing of the 2026 Topps Chrome Update Series Baseball review (out Dec 9) from eBay sold
listings (LH_Sold=1&LH_Complete=1, newest first, 240 results a search), read Dec 9 about 19:30 UTC in the browser pane.
Boxes: 'hobby box' search, single sealed boxes only (jumbo, mega, cases, lots, break spots, FDI and multi-box titles
excluded by title); mega: 'mega box' search, baseball titles only (the basketball Chrome Update mega shares the search).
Singles: '<player> -box -case -break -lot' per rookie, base = USC number in the title with no parallel or insert word;
'auto -box -case -break -lot -jumbo' for autographs (the search also catches the basketball set's Chrome Update
autographs, so that count is stated as such). Idempotent: skipped when the review already carries the Dec 9 note."""
import json, os, re
P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'src/index.src.html')
s = open(P).read()
SLUG = 'topps-chrome-update-2026'
READ = 'Release day, Dec 9 (eBay sold listings read Dec 9, about 18:50 UTC, in the browser pane): '

m = re.search(r'^( /\* ' + re.escape(SLUG) + r' \*/)(\{.*\})(,?)$', s, re.M)
assert m, SLUG
r = json.loads(m.group(2))
if any(n.startswith(READ) for n in r['deep']['notes']):
    print('skip', SLUG); raise SystemExit
r['when'] = 'Out Dec 9 · prices Dec 9'
r['facts'][0] = r['facts'][0].rstrip('.') + '. Dec 9 re-read: $389.99 median on 29 single hobby boxes sold Dec 8 to 9 (28 of them $369.99 to $400, one at $559.99; $380 on the 12 sold on release day), up $20 on the presale median and $140 over the $249.99 Topps release-day price'
r['facts'][1] = r['facts'][1].rstrip('.') + '. Dec 9 re-read: jumbo $739.99 median on 13 single boxes Dec 8 to 9 ($649.99 to $829.99), up $40 on presale; mega $99 median on 25 sales Dec 8 to 9 ($97.93 on 37 since Dec 4, $77 to $189)'
r['facts'][4] = ('First singles (Dec 4 to 9, from FDI, retail and release-day hobby boxes): Murakami USC1 base $5 (6 sales, $3.99 to $5.99), Refractor $5 and $9 (2); Griffin USC200 base $6.49 median (6, $2.50 to $15; $2.95 and $2.99 on Dec 9), Refractor $6.99 and $10.50 (2), Gold Refractor /50 $275 (1, Dec 9); McGonigle USC150 base $5 (4, $3.99 to $5), Refractor $14 and $14.99 (2, Dec 9). '
                 'No Griffin, McGonigle or Murakami autograph has sold; the one FDI Molten Mercury /13 sold is Ceddanne Rafaela at $65')
sec = r['deep']['sections']
t1 = sec[0]['items']
t1[0]['p'] = 'First numbered Refractor of the three: Griffin USC200 Gold Refractor /50 $275 (one sale, Dec 9). No McGonigle or Murakami numbered Refractor sale read by Dec 9. Plain Refractors: Griffin $6.99 and $10.50, McGonigle $14 and $14.99, Murakami $5 and $9 (two sales each, Dec 8 to 9). ' + t1[0]['p'].replace('No numbered Refractor of any of the three has sold yet (Dec 7). ', '')
t1[3]['p'] = 'Dec 9: 169 autographs titled 2026 Topps Chrome Update sold Dec 4 to 9 (30 on release day) at a $32 median, 48 of them under $20; the search also catches the basketball set\'s Chrome Update autographs. Baseball tops: Hao-Yu Lee Rookie Autograph Blue /150 $349.99 and Green RayWave /99 $349.99 (Dec 8 to 9), Chase DeLauter White Refractor /30 $249.99 (Dec 9), Payton Tolle /75 $224.99 (Dec 5), Bryce Eldridge Purple Lava /225 $199.99 (Dec 9). ' + t1[3]['p']
t2 = sec[1]['items']
t2[0]['p'] = 'Dec 9: USC200 base $6.49 median (6 sales Dec 5 to 9, $2.50 to $15; the two release-day sales $2.95 and $2.99) · Refractor $6.99 and $10.50 (2) · Gold Refractor /50 $275 (1, Dec 9) · Diamond Impact DI-30 $4.50 to $13 (5, Dec 9). ' + t2[0]['p']
t2[1]['p'] = 'Dec 9: USC150 base $5 median (4 sales Dec 8 to 9, $3.99 to $5) · Refractor $14 and $14.99 (2, Dec 9) · Clutch Gene $19 (1) · Chrome Rivals RVH-35 $12.75 (1). ' + t2[1]['p'].replace('No USC150 base sale read', 'The first base sales came on Dec 8')
t2[2]['p'] = 'Dec 9: USC1 base $5 median (6 sales Dec 4 to 9, $3.99 to $5.99) · Refractor $5 and $9 (2, Dec 8 to 9) · Diamond Impact DI-17 $3.99 to $5.99 (4, Dec 9). ' + t2[2]['p']
r['deep']['notes'].append(READ + 'single hobby boxes $389.99 median on 29 sales Dec 8 to 9 (28 of them $369.99 to $400, one at $559.99; $380 median on the 12 sold on Dec 9, $369.99 to $399.99); jumbo $739.99 median on 13 single boxes Dec 8 to 9 ($649.99 to $829.99; a two-box lot at $1,375 excluded); mega $99 median on 25 baseball mega boxes Dec 8 to 9, $97.93 on 37 since Dec 4 ($77 to $189). Base rookies: Murakami USC1 $5 on 6, Griffin USC200 $6.49 on 6, McGonigle USC150 $5 on 4; plain Refractors two sales apiece ($5 to $15); the one numbered Refractor of the three is Griffin\'s Gold /50 at $275 on Dec 9. 169 autographs titled 2026 Topps Chrome Update sold Dec 4 to 9 at a $32 median (the basketball set\'s autographs share the search); no Griffin, McGonigle or Murakami autograph yet. Release-day counts are one afternoon of sales; the box medians and the top rookies get a full read next week.')
r['deep']['notes'] = [n for n in r['deep']['notes'] if not n.startswith('Still pending:')]
r['deep']['notes'].insert(len(r['deep']['notes']) - 2, 'Still pending: any Griffin, McGonigle or Murakami autograph, Helix or Shadow Etch sale, McGonigle and Murakami numbered Refractors, and the pack odds. Next refresh after the first full week of release sales.')
r['deep']['src'] = r['deep']['src'].rstrip('.') + '; release-day boxes and singles re-read Dec 9 from eBay sold listings in the browser pane (sales Dec 8 to 9, counts and ranges stated per line).'
line = m.group(1) + json.dumps(r, ensure_ascii=False, separators=(',', ':')) + m.group(3)
s = s[:m.start()] + line + s[m.end():]
open(P, 'w').write(s)
print('ok', SLUG)
