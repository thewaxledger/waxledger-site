"""Dec 11, 2026 release-day re-pricing of the 2026-27 Topps NBA Hoops Basketball review (out Dec 10) from eBay sold
listings (LH_Sold=1&LH_Complete=1, newest first, 240 results a search), read Dec 11 about 18:20 UTC in the browser pane
(same-origin fetch of the search page; results kept in localStorage `wlHoopsDec11` on ebay.com).
Boxes: 'hobby box -break -pyt -spot -lot -case -random -team -flagship', single sealed boxes only (rip-and-ship listings,
multi-box titles and the Flagship boxes the search still returns excluded by title); the plain search is 240 break
spots deep before it reaches a box, so the exclusions are needed. Singles: '2026-27 hoops <player> -box -case -break
-lot' per rookie, base = no insert, parallel or number word in the title; 'auto -box -case -break -lot -flagship' for
autographs; 'hooptopia' for the case hit. Idempotent: skipped when the review already carries the Dec 11 note."""
import json, os, re
P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'src/index.src.html')
s = open(P).read()
SLUG = 'topps-hoops-bk-2026-27'
READ = 'Release day plus one, Dec 11 (eBay sold listings read Dec 11, about 18:20 UTC, in the browser pane): '

m = re.search(r'^( /\* ' + re.escape(SLUG) + r' \*/)(\{.*\})(,?)$', s, re.M)
assert m, SLUG
r = json.loads(m.group(2))
if any(n.startswith(READ) for n in r['deep']['notes']):
    print('skip', SLUG); raise SystemExit
r['when'] = 'Out Dec 10 · prices Dec 11'
r['facts'][0] = r['facts'][0].rstrip('.') + '. Dec 11 re-read: $202.49 median on 12 single sealed hobby boxes sold Dec 10 to 11 ($194.99 to $242.16, nine of them $194.99 to $213.95), $17 under the presale median and $2.50 over the $199.99 Topps release-day price'
r['facts'][1] = r['facts'][1].rstrip('.') + '. Dec 11 re-read: two more mega presales at $69.97 (Dec 8) and $80.71 (Dec 9, ships Dec 17); value blasters $29.99 and $30 (Dec 10 to 11)'
r['facts'][5] = ('First singles (Dec 9 to 11, from release-day hobby and retail boxes): Dybantsa #211 base $3.99 median on 14 sales ($1.99 to $11.99), Peterson #212 $3.25 on 6, Boozer #213 $3.50 on 6, Wilson #214 $4.48 on 14. '
                 'First rookie autographs: Caleb Wilson Rookie Signatures HRS-CW $299.99 (Dec 9) and his Purple Pixel Burst autograph /99 $400 (Dec 10); Darryn Peterson Base Hoops Signatures Rookies BHSR-DP $195 (Dec 11); no Dybantsa or Boozer autograph has sold. '
                 'Case hit: Wembanyama Hooptopia $600 (one sale, Dec 10). 41 autographs titled 2026-27 Hoops sold Dec 9 to 11 at a $19.99 median, 22 of them under $20')
sec = r['deep']['sections']
t1 = sec[0]['items']
t1[0]['p'] = 'Dec 11: Caleb Wilson HRS-CW $299.99 (one sale, Dec 9), his Purple Pixel Burst autograph /99 $400 (Dec 10). No Dybantsa, Peterson or Boozer Rookie Signatures sale read; Peterson\'s Base Hoops Signatures Rookies BHSR-DP (the 45-card hobby rookie set, not this one) went $195 on Dec 11. ' + t1[0]['p'].replace('Pending. ', '')
t1[1]['p'] = 'Dec 11: no 2026-27 Rookie First Signs sale read (mega and blaster boxes ship Dec 17). ' + t1[1]['p'].replace('Pending. ', '')
t1[2]['p'] = 'Dec 11: Wembanyama HT-4 $600 (one sale, Dec 10); LeBron HT-2 Pixel Burst $19.99 (one sale, Dec 10, an unnumbered parallel rather than the case hit). ' + t1[2]['p'].replace('Pending; a new insert with no prior-year sale to compare. ', '')
t1[3]['p'] = 'Dec 11: no dual or triple sale read. ' + t1[3]['p'].replace('Pending; ', '')
t1[4]['p'] = 'Dec 11: Wilson Yellow Pixel Burst /275 $50 (one sale, Dec 10); no numbered Dybantsa, Peterson or Boozer parallel read, Dybantsa\'s unnumbered Rainbow Foil $9.99 and Light Burst $17.95 (one each). ' + t1[4]['p'].replace('Pending. ', '')
t2 = sec[1]['items']
t2[0]['p'] = 'Dec 11: #211 base $3.99 median on 14 sales Dec 10 to 11 ($1.99 to $11.99, nine of them $3 to $5) · Rainbow Foil $9.99 (1) · Light Burst $17.95 (1) · Next Episode NE-1 $4.99 to $10 (2), its Pixel Burst Pink /250 $16.05 (1, Dec 9) · Bounce House BH-21 $3.99 and $19.95 (2) · Digitized D-16 $5.99 and $6.99 (2) · Net 2 Net NTN-21 $9.99 (1). ' + t2[0]['p'].replace('Pending. ', '')
t2[1]['p'] = 'Dec 11: Peterson #212 base $3.25 median on 6 ($2.99 to $4.48), Next Episode NE-2 $4.99 to $8 (4), Net 2 Net NTN-22 $9.99 (2), its Green Hoops $16.99 (1); Boozer #213 base $3.50 on 6 ($2.49 to $4.99), Next Episode NE-3 $4.90 and $4.99, Digitized Pixel Burst $8.99; Wilson #214 base $4.48 on 14 ($1.75 to $9.99), Yellow Pixel Burst /275 $50, Green Hoops $4.99, Bounce House BH-24 $14.99 (2). ' + t2[1]['p'].replace('Pending. ', '')
t2[2]['p'] = 'Dec 11: rookie autographs of Braden Smith (Green /75 $38), Isaiah Evans (Green /75 $29.99), Alex Karaban ($25), Richie Saunders ($19.99), Jaden Bradley ($6.40) and Bennett Stirtz ($0.99) sold Dec 9 to 11 from the Base Hoops Signatures Rookies set; Keaton Wagler\'s /5 went $199.99 and Aday Mara\'s /99 $85.49. Base rookies outside the top four not read. ' + t2[2]['p'].replace('Pending; ', '')
t2[3]['p'] = 'Dec 11: Flagg\'s Base Hoops Signatures BHS-CF autograph $800 (one sale, Dec 10); Harper\'s Hoops Signs /99 $399.99 (Dec 11); Bailey\'s Hoops Signs $45 (Dec 10). Second-year base not read. ' + t2[3]['p'].replace('Pending. ', '')
t3 = sec[2]['items']
t3[0]['p'] = 'Dec 11: the rookies\' inserts are $4 to $10 cards (Next Episode $4.90 to $10, Digitized $5.99 to $6.99, Net 2 Net $8 to $9.99, Bounce House $3.99 to $19.95); the one numbered insert read is Dybantsa\'s Next Episode Pixel Burst Pink /250 at $16.05 (Dec 9). ' + t3[0]['p'].replace('Pending. ', '')
t3[1]['p'] = 'Dec 11: 41 autographs titled 2026-27 Hoops sold Dec 9 to 11 at a $19.99 median, 22 under $20 (Curated Signatures $4.75 to $22: Gordon, Bruce Brown, Blackman, Gafford, Landale, Agbaji, Quinten Post; J.R. Smith $20; Jeremy Lin $199.99). Veteran Hoops Signs: Banchero /50 $55, Derrick White $15, Kuzma Gold /50 $20, Markkanen BHS $17.99, RJ Barrett BHS $20. ' + t3[1]['p'].replace('Pending. ', '')
t3[2]['p'] = 'Dec 11: not read beyond the rookies; Dybantsa\'s Rainbow Foil is $9.99 (one sale). ' + t3[2]['p'].replace('Pending; ', '')
r['deep']['avoid'][0] = 'Paying over $200 on eBay for a box Topps sold for $199.99 on Dec 10: single sealed hobby boxes were $202.49 median on 12 sales Dec 10 to 11 ($194.99 to $242.16), down from $220 at presale. Mega, blaster and hanger boxes reach retail Dec 17; the blasters sold Dec 10 to 11 went $29.99 and $30.'
r['deep']['avoid'][4] = 'Reading one-day prices as settled. The 2026-27 singles above are two days of sales from the first hobby cases (base rookies on 6 to 14 sales each, every autograph and numbered parallel on one sale); the Flagg comparisons are what the same cards did seven months on. Next refresh after the first full week.'
r['deep']['notes'].append(READ + 'single sealed hobby boxes $202.49 median on 12 sales Dec 10 to 11 ($194.99 to $242.16; two rip-and-ship listings at $220.64 and $249 excluded), $2.50 over the $199.99 Topps release-day price and $17 under the $219.97 presale median; value blasters $29.99 and $30, mega presales $69.97 and $80.71. Base rookies Dec 10 to 11: Dybantsa #211 $3.99 median on 14 ($1.99 to $11.99), Peterson #212 $3.25 on 6, Boozer #213 $3.50 on 6, Wilson #214 $4.48 on 14; inserts $4 to $20; the first numbered parallels are Wilson\'s Yellow Pixel Burst /275 at $50 and Dybantsa\'s Next Episode Pink /250 at $16.05. Autographs: 41 titled 2026-27 Hoops sold Dec 9 to 11 at a $19.99 median (22 under $20); the rookie-class sales are Wilson\'s Rookie Signatures HRS-CW $299.99 (Dec 9) and Purple Pixel Burst /99 autograph $400 (Dec 10) and Peterson\'s Base Hoops Signatures Rookies BHSR-DP $195 (Dec 11); Flagg\'s BHS-CF autograph $800 and Harper\'s Hoops Signs /99 $399.99 lead the veterans; Wembanyama\'s Hooptopia case hit $600 (Dec 10). No Dybantsa or Boozer autograph, no Rookie First Signs and no dual had sold. Every autograph and parallel figure is a single sale.')
r['deep']['notes'] = [n for n in r['deep']['notes'] if not n.startswith('Still pending:')]
r['deep']['notes'].insert(len(r['deep']['notes']) - 2, 'Still pending: any Dybantsa or Boozer autograph, the Rookie First Signs (retail ships Dec 17), the rookie duals, the Hooptopia and rookie-autograph odds, and a second sale of anything numbered. Next refresh after the first full week of release sales.')
r['deep']['src'] = r['deep']['src'].rstrip('.') + '; release-day boxes and singles re-read Dec 11 from eBay sold listings in the browser pane (sales Dec 9 to 11, counts and ranges stated per line).'
line = m.group(1) + json.dumps(r, ensure_ascii=False, separators=(',', ':')) + m.group(3)
s = s[:m.start()] + line + s[m.end():]
open(P, 'w').write(s)
print('ok', SLUG)
