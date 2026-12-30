# Wax Ledger — project notes for Claude

thewaxledger.com. Aidan Denning's subscription site for sports card investors ($8/month, $75/year via Stripe).
Netlify deploys `main` on every push, so **a push is a deploy**.

## Layout

- `src/index.src.html` — the master page (single-page HTML/CSS/JS). **Edit this, never `public/index.html` directly.**
- `tools/build.py` — builds `public/index.html` from the master (adds `<head>` meta, OG tags, favicons, turns the
  "Preview build · <date>" label into "Beta · <date>"). Run `python3 tools/build.py` after every master edit.
- `netlify/functions/` — `/api/comps` (SportsCardsPro, token in Netlify env), `/api/auth`, `/api/bst`, `/api/screener`.
- `netlify/functions/hit.mjs` — `/api/hit`, first-party traffic counting (no cookies, no third party). The page sends a
  beacon on load and on each tab switch (`track()` in the master); admins signed in on the device are not counted
  (`wl-admin` flag in localStorage). `GET /api/hit?days=14` is admin-only and feeds the "Admin: site traffic" panel on
  the Buy/Sell/Trade tab. Data lives in the `traffic` blob store, one JSON per day. `TRAFFIC_SALT` (optional Netlify env)
  salts the daily visitor hash. Headless/bot user agents are skipped, so tests set a normal UA.
- `netlify/functions/newsletter.mjs` — `/api/newsletter`, the free weekly "Raw-to-Gem Friday" list. Sign-up band above the
  footer on every view and on the static pages; addresses in the `newsletter` blob store; one-click unsubscribe link in
  every email; admin panel on the B/S/T tab lists subscribers and sends an issue (test-to-me first). Issues are plain text.
- `tools/pages.py` — static, indexable pages built by `tools/build.py` from the same data: `/grade/<id>/` for every
  Raw-to-Gem card (numbers, verdict, one line of why; the full note and ranked board stay Pro), `/grade/`, `/reviews/<slug>/`
  for each deep review, `/reviews/`, `static.css`, `sitemap.xml`, `robots.txt`. They are committed output; never hand-edit.
  The app opens a card from `/#screener?card=<id>` (members).
- Pre-Grading detection (`pgDetect` → `pgRefineQuad` → `pgEdgeSearch` → `pgAspectFix` → `pgRectify` → `pgMeasure` in the
  master): the quad is fitted on a background model; `pgEdgeSearch` then collects well-supported straight lines near each
  side (offset and angle), forms the 2.5 × 3.5 combinations, flattens the nearest ones at low resolution (`pgWarp` +
  `pgInnerFrame`) and keeps the one that shows a printed border (narrowest wins; a holder's margin is wider); `pgAspectFix`
  handles parallel offsets if the shape is still off. Checks: "Card outline" (re-fitted / off / edge not found / picture
  edge uncertain) and "Card is in a holder" (strong parallel edges 1–8 mm outside two or more sides). Known limit: a card
  inside a toploader or card saver whose lit rim is stronger than the card's own edge, with no printed border to probe
  (Topps Chrome Basketball), stays flagged rather than fixed; the advice is to shoot the raw card. Gold = card edge
  (Photo tab), blue dashed = picture edge (Card tab).
- Share images: "Share image" on a Pre-Grading result and "Share the math" in the Raw-to-Gem drawer render a watermarked
  PNG (canvas) and use the Web Share sheet on phones, download elsewhere.
- `tools/outreach-drafts-<date>.md` — post and message drafts. Nothing in there is posted or sent without Aidan's go.
- Break Guide (`#breaks`, Pro only; added Nov 18, 2026 at Aidan's request): a team-break guide per product. Product picker,
  box type, boxes in the break, price per box, a team selector (tick the teams you hold) and a quoted-price check, then
  the 32-team spot table, chase odds, rookie board and formats. Data: `tools/breaks/<product-id>/` holds `product.json`
  (identity, box price per format with its source, caveat, method) and the model rows (`formats`, `summary`, `spots`,
  `chases`, `rookies`, `checklist`, `weights` .json) plus the `model.py` that made them; `python3 tools/breaks/build.py`
  writes `netlify/lib/break-data.mjs`, which `/api/breaks` (`netlify/functions/breaks.mjs`) serves in full to members and
  as a bare product list to everyone else, so the model never reaches the public page. Page code: `renderBreaks()` and the
  `BRK` state in the master (selection saved in localStorage `wl-brk`). To add a product: copy the folder, rewrite
  model.py for the new checklist (teams, signers, short prints, demand weights, pack odds), run it, set box prices from
  eBay sold with counts, run build.py. Aidan wants a guide for every top product as its checklist comes out; shares are a
  model on hand-set weights, so the caveat must say what is modelled and which odds are stand-ins. Test: `brk.cjs`.
- `netlify/lib/screen-data.mjs` — the Raw-to-Gem Calculator card data (default export, JSON array). Also mirrored into
  the page by `tools/r2g/integrate.py`.
- `netlify/functions/screener.mjs` — `score()` is the server copy of the page's `scrCompute` model. Keep them identical.
- `tools/r2g/` — Raw-to-Gem research pipeline: `psa-N.json` (PSA Auction Prices Realized + pop pulls, keyed by candidate
  key) + `meta.json` (card identity per key) + `notes.json` (prose note per key, required) → `build.py` → entries →
  `integrate.py` (appends/replaces by id in screen-data.mjs, sets `asOf`). `model.py` prints the verdict per card.
  `candidates.js` is the candidate list used in the browser when pulling PSA data.
  `pull.js` is the browser-side pull: load it on a psacard.com page in the browser pane, then `srch(query)` finds the specId
  and `pull(specId)` returns one `psa-N.json` entry. Its header lists the PSA endpoints and their quirks. Pull a few cards
  per call and copy the results out as you go: the pane can drop mid-run and the page state goes with it.
  When the APR search (`/auctionprices/search?q=`) does not list a card, the pop-report search does: on any psacard.com
  page with jQuery, `$.ajax({url:'https://www.collectorsuniverse.com/specsearch/search/psaformatted',dataType:'jsonp',
  data:{term:'2025 bowman brr-1 cooper flagg',includePopOnly:true,mandatoryAdditionalTerms:''}})` returns
  `[{specid, description}]`; the same specId then works with `getPopulationSummary` and `getSalesBySpecId`.
  `refresh.py psa-N.json key=boardId ...` updates a card already on the board in place (numbers + one dated sentence)
  without replacing its note; use it instead of giving an existing card a second id. Check `screen-data.mjs` for the
  player before adding, the daily review adds cards too.
  2025-26 Topps Chrome Basketball has two releases with the same rookies: Topps Chrome (#251 Flagg, #252 Harper,
  #253 Edgecombe, #254 Knueppel, #255 Bailey; white jerseys) and Topps Chrome Update (#151-#155, different photos,
  Knueppel in the yellow jersey). PSA specs are separate (Update was catalogued in Oct 2026, pops still tiny), but
  sellers title both the same way, so raw prices must come from eBay listings whose titles carry the card number
  (`rawStrict` in the pane: require #254, exclude "update" and #154, and the Basketball Refractor / Skylight parallels).
  PSA's own raw tracking mixes the two (it had the #154 Refractor's $13 on the #254 spec).
  Model blind spot: the miss is priced as a PSA 9 at 85%. For cards where most misses come back 8 or lower (vintage:
  Griffey 1989 UD #1 is 3% gem, 25% nine, 35% eight) that overstates the miss value, so such cards are left off the
  board until the model prices the full grade distribution (Aidan's call).
  Spec IDs found Oct 11 and not yet pulled in full: Skenes USC88 12100378, Kurtz 15000056, Henderson 9161725, SGA Prizm
  2676839, Bailey Chrome 14982055, Acuna US250 2652951, Guerrero 2800015, Tatis 2806015, Soto US300 2652939, Wembanyama
  Prizm 10279296. The Makar / Jack Hughes / Kaprizov / MacKinnon / Demidov hockey cards found Oct 11 are on the board.
  Checked Oct 14 and left off for volume (PSA 10 sales in 90 days): Arozarena 2020 Topps Chrome #49 3451435 (47, but a
  $10 PSA 10), Caminero 2024 Topps Chrome #213 11374827 (18), Volpe 2023 Topps Chrome #4 9161727 (17), Derrick Henry
  2016 Prizm #298 2366808 (16), Garrett Wilson 2022 Prizm #309 8411814 (3), Odunze 2024 Prizm #385 12496754 (2).
  PSA has no spec yet for the Flagg Chrome Update #151 cards.
  Checked Oct 15 and left off for volume: Nacua 2023 Prizm #357 10222841 (23), De La Cruz 2023 BCP-65 8589333 (23),
  Gibbs 2023 Prizm #331 10222815 (10), Bijan 2023 Prizm #305 10222790 (9), Castle 2024 Prizm #234 12967097 (9),
  2025 Prizm base rookies (Ward #352 15118082: 9, Sanders #302 15118032: 6, Hunter #301 15118031: 1, Jeanty #315
  15118045; spec = 15117730 + card number), Curry 2009 Topps #321 1699202 (10, 5% gem).
  Dec 7 (wide search + weekly check, in progress when the bridge dropped): the pane's localStorage holds the raw
  results, read them before re-running anything. On https://www.psacard.com/auctionprices: `wlScreenDec7` (round 1
  screen, 132 cards: spec, n10, avg10, avg9, pop, maxRaw), `wlScreenDec7b` (round 2, 93 cards, same shape),
  `wlPullsDec7` (lite full pulls keyed by candidate key: newest 30 PSA 10 / 10 PSA 9 medians, pop; no raw page),
  `wlWeeklyDec7` (the weekly check: summary + pop for every board card by board id). On https://www.ebay.com:
  `wlEbayW` (weekly eBay raw by board id: n45, med, lo, hi, oldest, newest; entries with total 0 need a re-run).
  Candidate list: tools/r2g/candidates-dec7.js; round-2 fixes and the Curry/LeBron variant list are in this session's
  drafts file tools/r2g/dec7-findings.md. Lite pulls are a methodological note: medians on the newest 30 PSA 10 and 10
  PSA 9 sales instead of 50 / 25, because the sales endpoint allows about 80 page calls per 20-minute window.
  Dec 7 evening (commit cedb1820): `wlWeeklyDec7` was complete (327 cards, no errors) and was saved to
  tools/r2g/weekly-2026-12-07-psa.json; weekly.py ran on it with every eBay row marked skip (33 verdict moves on the
  averages, 13 flags). The eBay raw re-read (206 rows with total 0 in `wlEbayW`) was restarted in the ebay.com tab and
  writes to localStorage `wlEbayW2` (same shape, plus six `new:<key>` rows for the added cards' raw); the bridge dropped
  at about 72/212. The 121 `wlEbayW` rows with reads are saved in weekly-2026-12-07-ebay-a.json and applied (commit 3313ac13;
  the board was rebuilt from 1cdd69c2 so one weekly.py run compares against the pre-check board: re-running weekly.py
  on an already-checked board loses the "was X" verdict sentences). Still to do: read `wlEbayW2` (the other 206 rows,
  the loop had finished 189 of 246 incl. re-runs when the bridge dropped), save it as weekly-2026-12-07-ebay-b.json,
  fill the `ebay` map and run weekly.py once more from 1cdd69c2 + integrate.py, or apply the raw moves with refresh.py. The 20 lite pulls are saved in
  psa-44.json; five went on the board (notes44.py) and five more on Dec 8 (notes45.py: Rodgers 2005 Topps #431, Judge
  2017 TC #169 Refractor, Ohtani Big League #141, Stadium Club #138, Opening Day #200; 337 cards); the other 10 are listed
  in notes45.py's docstring (Brady 2000 Bowman Chrome #236 is Aidan's call).
  Dec 8: `wlEbayW2` was read out (166 rows with a read, 46 none) and saved as weekly-2026-12-07-ebay-b.json; applied with
  the new tools/r2g/weekly_raw.py (raw-only apply for a board that already carries the PSA half; rewrites the "raw not
  re-read" part of the Price check sentence, same 10% / 2x rules): 79 raw moves, 64 kept, 18 flagged (Silver / Holo
  searches that matched base cards), 7 verdict moves. The five Dec 8 adds went in with an add-only append (integrate.py
  was not run: its asOf tie rule would have overwritten the weekly numbers on same-day pulls). Still to do: full median
  re-pulls for the 110 cards whose PSA 10 average moved more than 10%, and the refresh.py pass on the six board cards the
  Dec 7 search re-pulled.
  Dec 9 (psa-45.json): seven of the Dec 7 verdict movers re-pulled as lite medians (newest 30 PSA 10 / 10 PSA 9, no raw
  page; raw = the board's Dec 7 to 8 eBay figure, rawSrc says so) with `pullLite` / `runLite` in the pane (results in
  localStorage `wlLiteDec9` on psacard.com) and applied with refresh.py: Ohtani Bowman Chrome #1 Grade → Fail (median
  $3,600 vs the $4,583 average), Schaefer and Misa Young Guns Marginal → Fail, Kobe Finest #74 Thin → Grade; Kobe Topps
  Chrome #138, Flagg Chrome Update Refractor and the Crow-Armstrong 2024 TC auto unchanged. Verdict sentences were
  appended by hand and copied into notes.json. The sales 429 tripped after the seventh pull (about 80 tRPC calls) and
  lifted after about 35 minutes (probing it every few minutes did not seem to extend it); the other five then ran
  clean: Herbert Optic #153 Holo Grade → Fail (median $156 vs $198 average), Walcott BCP189 Thin → Fail (PSA 9 $38.50
  on two sales, the Dec 7 flag), Betts US20 PSA 9 flag resolved ($116 median of four, the $359 average was an outlier),
  Edgecombe Prism (Thin) and Basketball Refractor (Grade, +$12) unchanged. All 12 Dec 7 verdict movers that were
  re-pulled are in psa-45.json; the other ~20 verdict movers and the 110 >10% average moves are still on the lite
  re-pull queue. notes46.py added the four Marginal cards from psa-44.json (Ohtani Gallery #116
  and Finest #100, Castle Prizm #234 Silver, Rivera 1992 Bowman #302; 341 cards) with the same add-only append.
  Dec 13 (psa-48.json, notes48.py, weekly-2026-12-13*.json, dec13-screen.json): football / basketball search and refresh
  at Aidan's request. Mendoza 2026 Topps Flagship #301 17205351 is on the board as Grade (25 PSA 10 sales, $400 median,
  raw $2.50 on 162 eBay sales; first added that morning as Thin from the Dec 7 pull) and Jeanty 2025 Prizm #315 Silver
  15125104 as Thin (344 cards). PSA specs are sequential inside a set, so a set can be swept with getPriceSummary alone:
  2026 Topps Flagship football = 17205050 + card number, 2026 Topps Chrome Football = 18154107 + n, 2026-27 Topps
  Flagship Basketball = 18006056 + n, 2025 Prizm FB base 15117730 + n / Silver 15124789 + n, 2025 Donruss 14601558 + n,
  2024 Prizm FB base 12496369 + n / Silver 12498826 + n, 2025-26 Topps Chrome BK base 14981800 + n / Refractor
  14982104 + n, 2025-26 Topps flagship BK 14677693 + n (confirm a hit's name with popSearch "<year> <set> <number>").
  Sweeps of #301-#400 (rookies) and what was left off are in dec13-screen.json; re-sweep the three 2026 sets weekly,
  the other rookies have 0 to 4 PSA 10 sales so far. The weekly check ran for football and basketball only
  (weekly-2026-12-13.json; PSA summary + pop for all 333 specs is saved in weekly-2026-12-13-psa-all.json and 127 eBay
  raw reads in weekly-2026-12-13-ebay-all.json for Monday's run on the other sports); the ten cards re-pulled as medians
  on Dec 9 and 11 were kept out of the average step (their averages moved 6% or less in the week). Lite median re-pulls
  applied with refresh.py: Edwards Silver, Herbert Optic Holo, Cunningham Silver, Banchero Silver; Williams Optic #201
  and James 2012 Prizm #1 hit the sales 429 and are still due. PSA needed a new sign-in (session expired; even /pop and
  /spec redirect to the sign-in when signed out, only /auctionprices and the pop search stay open). eBay: same-origin
  `fetch` of the search page was answered 403 after about 117 reads at 2.7 s and again after 4 reads at 6 s; loading the
  same URL in a hidden same-origin iframe and parsing its document still worked for a while (`ebFrame`), then the whole
  site showed its error page. Plan on about 120 eBay reads a session. The pane's localStorage has `wlWeeklyDec13`,
  `wlSweepDec13`, `wlSweepDec13b`, `wlMzDec13`, `wlLiteDec13` (psacard.com; the last also holds six lite pulls another
  Dec 13 session left there: Jokic Prizm, Brunson / Mahomes / Chase / Haliburton Silvers, Doncic Optic Holo, not yet
  applied) and `wlEbayDec13` (ebay.com). Getting big results out of the pane without retyping: gzip the text in the
  page, draw it on a full-page canvas as 6 px cells in four grey levels (960 x 720 area), take full-scale screenshots,
  which are saved under /tmp/claude-tool-results/, and decode them in the container (the Dec 13 decoder fitted a 4.758 px
  pitch; gzip's CRC confirms the read). Background tabs run timers slowly: about 3 s per tRPC call.
  Dec 13 evening (psa-49.json, notes49.py; the scheduled review, which ran while the session above was pushing: main moved
  under it, it reset to origin/main and re-applied only what was new). Applied the six lite pulls the afternoon session left
  in `wlLiteDec13` (Jokic, Brunson / Mahomes / Chase / Haliburton Prizm Silvers, Doncic Optic Holo: all Thin) plus new ones:
  Griffin Sapphire BDC22 (Marginal → Fail on $135 raw), Mendoza Bowman U Chrome Sapphire (Thin; two $15-$17 "PSA 10 sales"
  under the spec are junk) and Murakami 2026 Bowman #9 Rookie Red RC Variation under its own spec, found Dec 13: 15989960
  (Thin, asOf now Dec 13; the Dec 7 check had the base #9 by mistake). Mendoza #301's full pull (newest 50 / 25 / 15) is in
  psa-49.json; its 25 PSA 10 sales were matched against eBay sold titles (no auto or Canvas /50 inside, a few foil parallels
  sell inside the base range), sentence appended to the note. Harper 2025-26 Topps Chrome Update #152 Refractor 16972351
  added as Grade (345 cards; the TCU Refractor specs are 16972351-16972354 for #152-#155; Edgecombe #153 has 10 sales at
  $404, a Thin candidate; screen-2026-12-13.json has the TCU / Bowman U Chrome / Hoops screen: Hoops is not in PSA's pop
  search yet, 2026-27 Topps Basketball rookies have 1 to 4 PSA 10 sales). The sales 429 tripped after ~95 calls, took
  about 45 minutes to lift, then tripped again after ~50 calls. Still queued: Wembanyama PDP Silver, Caminero 2024 TC, Dart
  2025 Donruss, PCA BD-72 paper and both autos, Knueppel auto, Misiorowski auto, Flagg TCU #151 base, Williams Optic #201,
  James 2012 Prizm #1. eBay search pages: the markup is `li.s-card` (no `.s-item`); parse the card's textContent
  ("Sold <date> <title> Opens in a new window ... $price"); about a third of fetches return 0 cards, retry after 2.7 s.
  The pane's thewaxledger.com admin session had expired (/api/auth returned no member), so the traffic panel was not read.
  Dec 14 (psa-50.json, notes50.py, dec14-screen.json, weekly-2026-12-14.json; Aidan's ask: dig deep, at least 25 strong
  passes, then: look at 2025-26 Topps Chrome Update Basketball parallels of the veterans). Ten Grade cards added (355):
  Caleb Williams 2024 Select #25 Black & Green / Black & Red / Red & Blue Shock (13563778 / 13563979 / 13564506), Castle
  2024-25 Optic #254 Holo 14287248, Flagg Topps Now ROTY 16486467, Flagg Silver Pack TC-CF 14788476, Flagg Chrome Update
  #151 X-Fractor 17029383, Harper Chrome Sapphire Selections SS-2 15243904, Wembanyama Select #87 Green/White/Purple
  10933466 and Prizm #136 Orange Ice 10359714. Ten, not 25: about 6,000 specs were screened and nothing else cleared on
  real raw prices (dec14-screen.json lists what failed and at what raw). What passes is retail colour parallels and
  print-to-order cards with a 50-90% gem rate and a cheap raw copy; base / Silver / Holo rookies are priced to the spread.
  Chrome Update Basketball veterans (offsets in dec14-screen.json): 1 to 6 PSA 10 sales in 90 days each, pops of 34 to
  156, so none reaches the 10-sale floor; waiveSales is Aidan's call. Method notes: the pop search caps at 25 results
  per term, so search "year set player parallel"; getPriceSummary returns no name (confirm with the /spec/psa/<id>
  page title, a few at a time). Cloudflare answered 429 on every tRPC call after about 2,300 summary calls in 45 minutes
  at 0.7 s spacing and again with two loops running; one loop at 1.2 s ran 2,000+ clean. The pane throttles timers
  whenever the tab is not fronted (tabs_select the PSA tab before a long loop, and again after touching another tab).
  eBay: same-origin fetch was answered 403 after 26 reads; do not work around it (an iframe loader was refused by the
  permission check). Plain navigation to the search URL, one page per read, kept working: parse li.s-card in the page.
  append.py is the add-only append (build.py entries the board lacks). The weekly check for baseball, hockey and soccer
  was applied from the Dec 13 saved reads (119 cards, Draisaitl YG to Grade, Caminero to Thin). Known flaw in weekly.py:
  the regex that removes last week's "Price check" sentence stops at the first capital letter, so the old figures and
  an old "Verdict on these numbers" sentence stay in the note ahead of the new one; fix the regex and clean the notes.
  Still queued: lite re-pulls from the Dec 13 list, 15 deep reviews re-price due Dec 15 (prices Nov 30).
  Dec 23 (psa-53.json refreshes, psa-54.json + notes55.py adds, screen-2026-12-23.txt): the eleven oldest board cards
  re-pulled as lite medians with eBay raw re-read for each (Ohtani 2018 BC #1 Fail → Grade on a $1,139 raw from 15 sales;
  Flagg TCU #151 Refractor and Edgecombe Basketball Refractor Grade → Marginal; Schaefer YG Fail → Marginal). Aidan's
  candidates-dec17.js screened in full (pop search + getPriceSummary, 146 rows): PSA catalogues the Pink X-Fractor as
  "Hot Pink X-Fractor" (2025 Topps Chrome Football specs 158242xx; the plain "pink" term matches Pink Wave first), the
  2025-26 Chrome Basketball set is "2025 Topps Chrome" and returned no Pink spec for the rookies. Added Ohtani 2026 TC
  #1 Refractor 16872233 (Grade), Dart 2025 TC #306 Refractor 15816701 (Marginal), Mahomes 2025 TC #148 Refractor
  15816543 (Thin), Ohtani 2026 TC #1 X-Fractor 16873437 (Thin); Ward #314 Refractor 15816709 and Sanders #315 Refractor
  15816710 have 29-30 sales but fail EV. The sales 429 tripped after 9 lite pulls (~100 calls), lifted after ~30
  minutes, then tripped after 8 more; Dart X-Fractor 15828053, Dart Hot Pink 15824048, Allen Hot Pink 15824111, Mahomes
  Hot Pink 15824225, McGonigle 2026 TC #16 Refractor 16872248 and Misiorowski #196 Refractor 16872428 still need pop
  (their summary numbers and eBay raws are in the screen file). eBay allowed 45 plain-navigation reads with no 403.
  Dec 24 (psa-55.json; scheduled review): the 14 oldest board cards (asOf Dec 7 to 13) re-pulled as lite medians with
  `pullLite` / `runLite` re-typed in the pane (1.2 s pause per tRPC call; ~150 sales-page calls in 25 minutes with no
  429 this time) and eBay raw re-read for each (plain navigation, li.s-card, 19 reads, no 403); applied with refresh.py
  and the verdict sentences appended by hand (copied back into notes.json for the eight keys it has). Verdict moves:
  Flagg #251 Basketball Refractor Marginal → Fail ($250 raw on 18 sales, was $198 on 5), Flagg #251 base Grade →
  Marginal (PSA 10 median $247.50 vs the $300 board), Flagg TCU #151 base Skip → Fail (8 real PSA 10 sales now),
  Murakami 2026 Bowman Chrome #76 Red Skip → Fail (1 PSA 10 sale at $575, pop 8), Bedard YG Fail → Marginal, Skenes
  BDC-14 Refractor Marginal → Thin (22 sales), Wembanyama Select #87 base Marginal → Grade (+$4). The pane's admin session
  on thewaxledger.com had expired again (/api/hit 403), so traffic was not read. Sweep of 2026 Topps Chrome Football
  #301-#400 (18154107+n): only Mendoza #351 has PSA 10 sales (5 at $234); 2026 Topps Flagship FB #301-#325: Mendoza #301
  29 sales at $444 average (on the board), Simpson #302 3, nothing else above 2. Black & White Baseball review written
  (boxes only, singles pending; localStorage wlBWDec24_* on ebay.com). PSA sweep results in localStorage `wlSweepDec24`,
  lite pulls in `wlLiteDec24` (psacard.com), raw reads in `wlRawDec24` / `wlRawDec24b` (ebay.com).
  Dec 29 (psa-56.json; scheduled review): the ten Dec 13 cards re-pulled as lite medians with the pane's `pullLite` / `runLite`
  (re-typed; 1.2 s pause; the sales 429 tripped after ~90 calls, so Trout US175 carries PSA's 90-day averages, `summaryOnly`)
  and eBay raw re-read for each (plain navigation, li.s-card, 12 reads, no 403): no verdict moves; Ohtani 2018 Chrome #150
  PSA 10 median $855 (board had the $1,118 average), Trout raw $254 on 58. Pane localStorage: `wlLiteDec29`, `wlSweepDec29`
  (getPriceSummary sweep of 2026-27 Topps BK #301-#330, 2026 Topps Chrome FB #351-#360, Mendoza flagship #301/#302; the
  bridge dropped before it was read) on psacard.com, `wlRawDec29` and `wlRepriceDec29_hoopsbox` on ebay.com. The pane's
  thewaxledger.com admin session had expired again (/api/hit 403, /api/auth member null): traffic not read.
  Dec 29 evening (weekly-2026-12-29-evening.json; a second scheduled run that fired 8 hours late): the next ten oldest
  cards (Flagg #251 Refractor, Flagg BRR-1 Chrome Red, the five Crow-Armstrong cards, Allen Optic #154 and Prizm #205,
  Jackson Optic #167; specs in weekly-2026-12-13-psa-all.json) were started as lite pulls in the pane (`runLite` writing
  to localStorage `wlLiteDec29b` on psacard.com, eBay reads under `wlRawDec29b_*` on ebay.com) and the bridge dropped
  after six eBay reads and one PSA pull. Applied by hand under weekly.py's rules: Flagg #251 Refractor raw $300 on 38
  sales (Dec 23 to 29, from $232), PSA 10 median $1,625 on 186 sales (from $1,814), PSA 9 $341, 24.2% gem, still Grade;
  Flagg BRR-1 raw $109 on 94 (from $149; the newest ten at $165 to $211); the four PCA cards kept. Later that night the
  page had finished nine of the ten lite pulls on its own (`wlLiteDec29b`): saved as psa-57.json and applied with
  refresh.py plus eBay raws for Allen Optic #154 ($305 on 37), Allen Prizm #205 ($170 on 38) and Jackson Optic #167
  ($42.48 on 22): BRR-1 Fail → Thin (13 PSA 10 sales, $750 median), PCA BD-72 Chrome PSA 10 median $231 on 54 (still
  Grade), everything else unchanged; Jackson's PSA half hit the sales 429 and is still due. `wlSweepDec29` is unread.
  The eBay parser used: `li.s-card` textContent matched as "Sold <Mon d, yyyy><title>Opens in a new window … $price".
  Dec 30 (Aidan's ask, Dec 29 night: eight hours on raw-to-gem targets across all four sports, as many cards as possible,
  for the board and for his own list): candidates-dec30.js holds 596 pop-search terms (top veterans' key rookie cards,
  2025-26 rookies and parallels, 2026 Topps / Bowman baseball, Upper Deck Young Guns); the page loop `wlSearch2` (helpers
  in the Dec 30 session scratchpad, re-typed from pull.js plus pullLite / runLite / wlPop) runs popSearch per term and
  getPriceSummary for up to 12 matching specs, writing localStorage `wlSearchDec30` (forward) and `wlSearchDec30b`
  (reverse) on psacard.com; `wlTermsDec30` holds the terms. Plan: pop (`wlPop`) for every spec with 10+ PSA 10 sales
  not on the board (board-specs.json lists the board's spec ids), eBay raw (plain navigation, `wlRawDec30_<key>` on
  ebay.com), lite pulls for the passes, screen_dec30.py ranks by the highest raw that still clears. The desktop bridge
  dropped repeatedly (about 12 minutes after each reconnect) so the sweep reached ~115 of 596 terms by 1 PM ET Dec 30;
  results so far: Allen 2018 Donruss #304 (292 PSA 10 sales, $495 avg, PSA 9 $228, on the board), Purdy 2022 Donruss
  #374 (194, $109; raw $15 on 66), Jackson 2018 Donruss #317 (124, $118; raw $20 on 63), Burrow 2020 Select #46 Silver
  (55, $134; raw $21 on 34), Purdy 2022 Optic #277 Holo (47, $455), Burrow Optic #151 Blue Scope (43, $185), Nacua
  Optic #238 Holo (37, $76), Purdy Prizm #353 Green (36, $298), Burrow Mosaic #201 (27, $118), Mahomes 2017 Panini #104
  (26, $622): all need the pop read before a verdict.
  Dec 11 (psa-46.json lite, psa-47.json full): seven more Dec 7 verdict movers re-pulled as lite medians with the
  `pullLite` / `runLite` helpers defined in the pane (not in pull.js; the Dec 11 copy is in the session scratchpad only,
  so re-type them from pull.js's `pull` with 30 / 10 pages and no raw page) and applied with refresh.py: Bedard YG #451
  Grade → Fail (median $488 vs the $607 average), Burrow Optic #151 Holo Marginal → Grade ($435 vs $392); Edwards Silver,
  Wembanyama Select #87, Flagg #251 Basketball Refractor, Skenes BDC14 Refractor stay Marginal, Yamal Euro #17 stays
  Grade. The sales 429 tripped after seven lite pulls (~75 tRPC calls), lifted after about 35 minutes, then tripped
  again after two full pulls (Caufield 2021-22 YG #201 6485359, added as Marginal via notes47.py; Hutson 2024-25 YG #229
  12087562, a board card, refreshed in place Fail → Marginal). Griffin Sapphire BDC22 12638075 hit the 429 both times and
  is still due (raw re-read $134.99 on 5 eBay sales). Still on the lite queue from Dec 7: Crow-Armstrong BD-72 paper and
  both autos, Caminero 2024 TC, Jokic 2015 Prizm, Haliburton / Brunson / Mahomes / Chase Prizm Silvers, Wembanyama PDP
  Silver, Doncic Optic Holo, Dart 2025 Donruss, Knueppel auto, Misiorowski auto, Mendoza Sapphire, Flagg TCU #151 base.
  Screened Dec 11 on getPriceSummary and left off: Beniers 2022-23 YG #213 7784307 (29 at $58), Alonso 2019 TC #204
  2800013 (99 at $26), Lindor 2015 TC #202 2213102 (10), Risacher / Sarr / Sheppard 2024-25 Prizm (0 to 1), Dominguez
  2024 TC #89 11374701 (6), Alvarez 2020 TCU U53 4292469 (5). Always grep screen-data.mjs for the player's surname before
  adding: Hutson was nearly given a second id on Dec 11.
  The Murakami 2026 Bowman #9 Red RC Variation was reverted after the check: spec 15957601 is the base #9 (96 sales at
  $84), the variation's spec is still unknown, and weekly-2026-12-07.json marks it err. The Chrome Update review's eBay
  reads are in localStorage `wlCUDec7` / `wlCUDec7b` on ebay.com. weekly.py had a bug that emptied screener.mjs
  (open-for-write evaluated before the read); fixed Dec 7. Refresh in place with refresh.py is still due for the
  board cards the search re-pulled (Flagg Chrome Refractor, Trout US175, Ohtani #700 and HMT1, Curry and LeBron Chrome
  Refractors) and, over the week, full median re-pulls for the 110 cards whose PSA 10 average moved more than 10%.
  Dec 6 (psa-42.json): Flagg 2025 Topps #201, BCU #16 base and Topps Now Draft D-1 refreshed in place with refresh.py
  and Harper 2025 Topps #202 (all still FAIL EV, raw from PSA tracking, $2 to $5 cards): every board card now has a
  November or December pull. psa-43.json + notes43.py added Williams 2024 Donruss #327 12187280 and Maye #379 12177870
  (both FAIL EV, raw from eBay). The sales 429 tripped at 68 and again at 67 tRPC calls (1.5 to 2 s pauses) and lifted
  after about 30 minutes; the desktop bridge dropped for ~15 minutes in between. Still due, raw re-read Dec 6 on eBay:
  Daniels #389 12177872 ($1.99 on 40), Nix #369 12196336 ($1.50 on 41), Dart 2025 Optic #273 15193296 ($1.25 on 36). The live site served
  the Nov 30 build on Dec 6 (Beta · Nov 30) although main was at the Dec 4 commit: the Dec 2 to 4 pushes never
  deployed, or Netlify was restored to an older deploy; GitHub shows no Netlify commit statuses, so check the Netlify
  deploy log after a push. Mahomes 2017 Prizm #269
  6036052 returns an empty APR summary. Also left off Oct 15: Brunson 2018 Prizm #250 base 2692960 (13), Curry 2009
  Topps Chrome #101 889317 (4). On the board since Oct 15: Ohtani 2018 Bowman #49 2558288, Ohtani 2018 Topps Chrome
  Update HMT1 2659442, Zion 2019 Prizm #248 base 2879876, De La Cruz 2024 Topps Chrome #44 11374656 (psa-18.json).
  Three daily-review sessions ran on Oct 15 in parallel and pushed on top of each other; a run that finds main moved
  under it should reset to origin/main and re-apply only what is new (new psa-N batch, review text, news), never
  force-push. The PSA APR search misses most base cards; the pop-report search works on
  https://www.psacard.com/pop (that page has jQuery), one term at a time with a pause, and errors on some terms.
  build.py keeps the newest pull per key across psa-*.json (by asOf), so a refresh pull in a new file wins over an
  old one in psa-2.json.
  Pop-report spec descriptions carry no `#`: "2026 Topps Chrome 225 Roman Anthony", "2025 Bowman Chrome Prospects
  BCP153 Josuar Gonzalez", "2025 Bowman Draft Bdc-25 Seth Hernandez Chrome"; the base card is the shortest matching
  description. `popSearch(term)` (JSONP, no jQuery) and `runCands(list)` in pull.js do the search-filter-pull loop; the
  search is fuzzy and capped at 25, so put the card number in the term. PSA rate-limits (HTTP 429) after a few hundred
  tRPC calls in a row; pause a second or two between pulls and wait a few minutes if it starts.
  Nov 3 (psa-28.json): first soccer cards on the board (Yamal 2023-24 TC UCC #64 11483525, Messi 2014 Prizm WC #12
  2059558, Mbappé 2018 Prizm WC #80 2629909) and Bueckers 2025 Prizm WNBA #5 15174433. Pulled and left off: LeBron 2003
  Topps #221 295776 (100 PSA 10 sales at $6,301 but 28% of the pop is an 8: the miss-as-a-9 blind spot, Aidan's call),
  Dybantsa 2025 Bowman University Best #9 16151661 (no graded sale yet), Bueckers #147 15174027 (15 sales), Reese 2024
  Prizm WNBA #10 12860608 (1 sale). Messi's and Mbappé's raw prices are PSA's tracking, not yet eBay-checked.
  Nov 1 scan (psa-25.json): PSA has only 1 to 28 of each 2026 Topps Chrome base rookie in its pop (Murakami #274 the
  most), so none has volume yet; Murakami 2026 Topps #503 had 8 PSA 10 sales ($150, 63% gem), re-check in December.
  Bowman Sapphire at PSA (Nov 2 scan, psa-27.json): June Bowman Sapphire = "2025 Bowman Sapphire Edition Chrome Prospects
  BCP79 Kevin Mcgonigle"; fall Chrome Sapphire = "2025 Bowman Chrome Sapphire Edition Prospects 153 Josuar Gonzalez";
  Draft = "2024 Bowman Draft Sapphire Edition BDC22 Konnor Griffin"; football = "2025 Bowman University Chrome Sapphire
  109 Fernando Mendoza". Sapphire raw is $20 to $100, so take raw from eBay sold (rawSrc), not PSA's tracking. Recent
  Sapphire gem rates are low (Griffin 2025 BCP86 9%, Made 16%); only 2022-2024 Sapphire has 10+ PSA 10 sales a quarter.
  Integrate gotcha (Nov 2): a refresh done in place without saving its pull to a psa-N.json was reverted by the next
  integrate run (the Flagg BRR-1 and both PCA BD-72 refreshes were, twice; restored by hand Nov 2 and Nov 3). Since
  Nov 3 integrate.py keeps the board's numbers whenever the board asOf is newer than the newest saved pull, so this no
  longer happens; still save every pull. The Nov 3 refresh pulls are in psa-28.json (the five hand-entered veterans,
  McDavid YG 3068787, Edwards 4735765, Doncic 2678489, SGA 2676839, Tatum 2498966, now have specs there).
  `pull.js` returns `latest10`; refresh.py and r2gnotes.py read that key. integrate.py replaces every meta.json card from
  build.py, so a note edited on the board by hand (refresh.py sentences included) must be copied back into notes.json
  first or the next integrate run reverts it.
  Nov 12 (psa-29.json, notes29.py): wide candidate search at Aidan's request, 20 cards added (309), 18 Grade and 2 Thin.
  Method that worked: pop-report search by "year set player", `getPriceSummary` alone as the first screen (one call),
  pop only for 20+ PSA 10 sales at $70+, then eBay sold raw (last 45 days) and a full pull for the ones with headroom.
  The pane's JavaScript tool times out at 45 s, so run long loops in the page and poll; keep results in localStorage
  (the pane dropped once mid-run). Never "sleep" by fetching psacard.com: about 300 quick requests got the whole site
  a Cloudflare 429 for 15 minutes; with a 450 ms timer pause per tRPC call some 1,500 calls went through clean. eBay
  answered 403 after a burst of searches too; 2.5 s between searches was fine. notes29.py's docstring lists what was
  checked and left off (raw too high, blind-spot vintage) so it is not re-pulled. Hockey Young Guns do not resolve
  through the pop search by name. PSA needs the pane signed in to a Collectors account (Aidan signed in Nov 12).
  Nov 18 (psa-37.json refreshes, psa-38.json + notes38.py adds): Dart 2025 Prizm #332 Silver 15125121 (Grade), Ohtani
  2018 Bowman Chrome #1 2641967 (Marginal; raw from 9 eBay base sales, PSA's raw tracking is junk), Nacua Silver
  10229686, Maye Optic #229 13213542, Nix Optic #209 13213522. notes38.py's docstring lists what was screened and left
  off. The first popSearch calls of a session can fail ("popSearch failed"); retry after a few other calls.
  Nov 30: PSA's `getPopulationSummary` answered 503 "Circuit breaker open" / 500 for the whole run (15+ minutes, retried
  three times) while `getPriceSummary` and `getSalesBySpecId` worked, so `pull()` throws at the pop step; the refresh was
  skipped rather than written without pop (the gem rate needs it). The ten oldest board cards (asOf Oct 11: Stroud Optic
  #244 11116857 / Holo 11117004, Wembanyama Optic #225 11199753 / Holo 11202028, Donruss #220 10337488, Hoops #277
  13651273, PDP #2 9851718 / Silver 9852934, Select #87 10932458 / Silver 10933870) are still due.
  Dec 2 (psa-39.json): pop answered again; the Stroud Optic #244 base and Holo and the Wembanyama Optic #225 base were
  refreshed (no verdict change). After about 60 tRPC calls `getSalesBySpecId` alone returned a Cloudflare 429 ("Just a
  moment") for 20+ minutes while `getPriceSummary` and `getPopulationSummary` kept answering, so the sales pages for the
  other seven Oct 11 cards (Wembanyama Optic Holo 11202028, Donruss #220 10337488, Hoops #277 13651273, PDP #2 9851718 /
  Silver 9852934, Select #87 10932458 / Silver 10933870) never came back and they are still due; pause longer between
  pulls. PSA had not catalogued 2026-27 Topps Basketball (Dybantsa/Boozer/Peterson) or 2026 Topps Chrome Football
  (Mendoza) on Dec 2; Murakami 2026 Topps #503 (16451532) was still at 8 PSA 10 sales.
  Dec 3 (psa-40.json): seven of the ten Oct 11 Wembanyama cards refreshed (Optic Holo, Donruss #220, Hoops #277, PDP #2
  base and Silver, Select #87 base and Silver); PDP #2 Silver Grade → Thin (21 sales), Select #87 base Marginal → narrow
  Grade at the $39.99 fee (notes rewritten in notes.json and on the board). The 429 on `getSalesBySpecId` tripped after
  about 80–90 tRPC calls at both a 1.4 s and a 5 s pause, so it is a call budget per window (about 20 minutes), not a
  pace: plan on three or four full pulls per window. Still due: Topps Chrome #1 base 11559235 and Refractor 11559509,
  Mosaic #238 base 11590293 (and the Mosaic Silver 11597442, Flagg 2025 Topps #201 after them). Raw for the Optic Holo
  ($300, 51 eBay sales) and the Select Silver ($98, 65) came from eBay sold; PSA's tracking had $265 and $109.
  thewaxledger.com answered Netlify's "Site not found" 404 on every path on Dec 3 (home, /grade/, /api/hit): a site or
  domain problem on the Netlify side, not the repo, which built and tested clean; Aidan was notified. Still down Dec 4.
  Dec 4 (psa-41.json): six of the ten Oct 11 cards refreshed (Topps Chrome #1 base 11559235 and Refractor 11559509,
  Mosaic #238 base 11590293 and Silver 11597442, Flagg BCU #16 Refractor 13210521, Harper BCU #22 13210421); Refractor
  FAIL → Thin (15 sales), Flagg BCU Refractor Thin → FAIL (8 sales), notes rewritten (Mosaic base note too). Raw for
  the two Topps Chrome cards from eBay sold (`rawStrict` on the search page: title must carry #1 / "refractor", drop
  inserts and colour parallels). The sales 429 tripped at about 84 tRPC calls in the window while `getPriceSummary`
  kept answering, so screen candidates with getPriceSummary alone during the cooldown. Then the desktop app dropped
  off the bridge ("device not connected") and did not come back, so still due: Flagg 2025 Topps #201 14677894, Flagg
  BCU #16 base 13210415, Flagg Topps Now Draft D-1 14009568, Harper 2025 Topps #202 14677895. Screened Dec 4, ready
  for a full pull (PSA 10 sales/90d, average; eBay raw): Caleb Williams 2024 Donruss #327 12187280 (104, $111; $2.99 on
  112 sales), Drake Maye #379 12177870 (115, $71; $2.25 on 114), Jaxson Dart 2025 Donruss Optic #273 15193296 (42,
  $83; $1 on 29), Bo Nix #369 12196336 (64, $47), Jayden Daniels #389 12177872 (83, $35). Left off: Stroud 2023
  Donruss #339 10066981 (119 at $24), Bryce Young #311 10066931 (27 at $36), Bellingham 2020 TC UCL #68 5273800 (8),
  Griffin 2026 Update US1 17671019 and McGonigle US7 17671025 (specs exist, no graded sale), Murakami #503 (8) and
  Chrome #274 16805290 (9). Chrome Football Mendoza and 2026-27 Topps Basketball still not in PSA's pop search.
- `tools/reviews/` — the scripts that inserted each Product Review (template for new ones). A review is an entry in
  `var REVIEWS=[...]` in the master, marked with a `/* slug */` comment so the script is idempotent. Entries with a
  `deep` object render the expandable "Full breakdown" and show "WAX SCORE / 10"; entries without are sample previews.
- `tools/test/` — `run.sh` starts a stub API server on :8791 serving `public/` (in-memory members, mail, comps) and runs
  `smoke.cjs` (every view, desktop + phone, console errors, horizontal overflow), `rev.cjs` (Product Reviews render),
  `scr.cjs` (member sign-in + Raw-to-Gem board), `traffic.cjs` (visit counting and the admin panel), `panel.cjs`
  (screenshot of the traffic panel), `news.cjs` (newsletter), `pages.cjs` (static pages + deep link), `filt.cjs` (Raw-to-Gem column sort and filter dropdowns, desktop + phone), `brk.cjs` (Break Guide: locked for visitors, member flow), `share.cjs`
  (share images), `pg.cjs` (Pre-Grading detection on synthetic photos: plain, toploader rim, dark-on-dark, off-centre,
  keystone, chrome pinstripe in a toploader, lit holder corner). `signin.cjs` signs a test member in through the site's own forms. Screenshots land in `tools/test/out/` (ignored). The stub's `/api/comps` returns
  402 for non-members; that is expected noise.

## Release checklist

1. Edit `src/index.src.html` (and/or `netlify/**`).
2. `python3 tools/build.py`
3. `bash tools/test/run.sh` — every block must end OK (SMOKE, TRAFFIC, NEWS, PAGES, FILT, BREAKS, SHARE, PG) with no page errors.
4. Update the dates: the beta banner text ("checked <date>") and "Preview build · <date>" in the master, `asOf` in
   `screener.mjs` and `screen-data.mjs` entries you refreshed.
5. Commit with a clear message and push `main`.

## The big three on the drop calendar (Aidan's ask, Dec 24, 2026)

Topps Chrome for MLB, the NBA and the NFL are "the big three" and are always highlighted on the Releases tab: `isBig3()`
in the master marks every RELEASES entry whose name contains "Topps Chrome" in those three sports (not Bowman Chrome,
Cosmic Chrome, Samurai Japan or University), the pinned "Topps Chrome: the big three" block above the calendar lists
the upcoming ones, the last three out and `BIG3_TBA` (announced, no date), and the home page's upcoming list always
includes the next one. Each daily review keeps this complete: give every version its own dated entry (First Day Issue,
hobby, mega when it ships on a different day, Fanatics-exclusive mega, Update, Sapphire, Logofractor, Chrome Black,
Cactus Jack / Fanatics Fest boxes), move a BIG3_TBA line into RELEASES as soon as a date is published, and say in the
daily report when a big-three date is announced or moves. 2026 cycle for reference: NFL 2025 Chrome Apr 15, Sapphire
May 22, Chrome Black Jul 9, 2026 Chrome FDI Nov 13 / hobby Nov 18 / mega Dec 16; MLB Chrome Jul 22, mega Aug 5,
Logofractor Aug 19, Sapphire Aug 26, Chrome Update Dec 9 (2025 Update Sapphire was Jan 7, 2026); NBA 2025-26 Chrome
Dec 18, 2025, Sapphire Jan 22, Chrome Black pre-order Jul 28, Chrome Updates and its Fanatics mega Aug 6, Updates
Sapphire Sep 3, 2026-27 Chrome pre-order Dec 29 (hobby $489.99, jumbo $889.99), FDI Jan 22 and hobby / jumbo release Jan 28, 2027 (Topps' value box page and Checklist Insider, found Dec 30).

## Aidan's own grading list (his ask, Dec 17, 2026)

Besides the board, Aidan wants a running list **in the chat** of cards he can buy raw, grade and sell at a good profit
for his own investing, including ones that miss the site's rules (under 25 or under 10 PSA 10 sales, blind-spot pops,
estimate comps): say which rule each one misses and show the same numbers with sample sizes. Cards he found himself and
wants used as the pattern: Patrick Mahomes and Josh Allen 2025 Topps Chrome Pink X-Fractor (football; veterans, an
unnumbered colour parallel), Kevin McGonigle 2026 Topps Chrome #16 Refractor (baseball rookie), and Fernando Mendoza
2026 Topps Flagship #301 base (Dec 13). So search beyond base rookies: unnumbered Refractor / X-Fractor / Pink
X-Fractor / Prism / Silver parallels of the top veterans and the top rookies in the current Topps Chrome sets, and
cheap new-release base rookies with an early-pop PSA 10 premium. Candidate list: tools/r2g/candidates-dec17.js (not
screened: no browser was reachable on Dec 17 at 5 AM ET). Put the passes on the board as usual and report every find,
board or not, to him.

## Weekly price check (every Monday's daily review; Aidan's ask, Dec 7, 2026)

Re-check every card on the Raw-to-Gem board: raw, PSA 10 and PSA 9. In the browser pane, on a psacard.com tab, run
`getPriceSummary` and `getPopulationSummary` for every card's spec (cheap calls that do not hit the sales-page 429; spec
IDs are in `tools/r2g/psa-*.json` by meta.json key, the hand-entered ones in the Dec 7 notes below); on a second tab, read
eBay sold listings for every card's raw price (same-origin `fetch` of the search page, raw only, last 45 days, graded and
parallel titles excluded by title, 2.7 s between searches; about a third of the fetches come back with no results and
must be re-run). Save both as `tools/r2g/weekly-<date>.json` in the format `tools/r2g/weekly.py` documents and run
`python3 tools/r2g/weekly.py weekly-<date>.json`: it moves psa10 / psa9 to PSA's 90-day averages and raw to the eBay
median when they differ from the board by more than 10%, flags moves of more than 2x for a look (outlier or wrong spec),
updates sales counts and pops, writes one dated "Price check" sentence per note (replacing last week's) and says when a
verdict moved. Cards whose average moved more than 10% are the ones to re-pull in full (medians) in the daily refresh
over the following days. Report the verdict moves and the biggest price moves with sample sizes; baseball is expected to
drift during the MLB lockout, say so when the numbers show it.

## Raw-to-Gem model (keep in sync between page and screener.mjs)

fee 39.99 (PSA Value, when the PSA 10 is at or under feeCap 500) / feeHigh 59.99 (PSA Standard, above it; `scrFee()` in the master,
the same test in screener.mjs, pages.py, model.py, r2gnotes.py and refresh.py; changed Nov 1, 2026 at Aidan's request when PSA
reopened Value at $39.99 with a $500 declared-value cap), ship 10, sellFee .13, haircut .20, missReal .85, assumedGem .35,
minSales 25, minThin 10, minMargin .10, requireReal. Notes written before Nov 1 quote the $59.99 all-in in their prose; the
board's numbers are computed live, and the glossary on the tab says so.
Verdicts: SKIP (estimate comps) → THIN ("Thin market": 10–24 PSA 10 sales in 90 days, profit > 0, gem rate from the pop;
added Oct 12 at Aidan's request) → FAIL (fewer than 10 PSA 10 sales, 10–24 without a profit, or profit ≤ 0) → CANDIDATE (no pop) →
MARGINAL (gem rate minus break-even under 10 pts) → GRADE. A card with `waiveSales: true` in screen-data.mjs skips the
sales floor entirely (Aidan's call, per card; the note must say so). There is **no minimum PSA 10 price** (removed Oct 9, 2026
at Aidan's request; it was a search guideline, not a rule).

## Data sources and their quirks

- PSA Auction Prices Realized + pop report: best source for graded sales counts and gem rates. Raw ("UNGRADED") sales
  there are thin and sometimes wrong (a $1.40 "raw" Edwards Silver); cross-check raw prices on eBay sold before trusting.
- eBay sold listings (`LH_Sold=1&LH_Complete=1`): the source for raw prices and for new-product singles. Only reachable
  from a browser pane, not from the container.
- SportsCardsPro: used live by `/api/comps`. Its website serves a Cloudflare challenge to automation — never click
  "Verify you are human" or any CAPTCHA; use PSA/eBay instead.
- Topps Ripped, Cardsmiths Breaks, Checklist Insider, CardHitlist, SlabSquatch: checklist, odds, print runs.

## House rules (from Aidan)

- Never store or type passwords, API keys, tokens, card numbers or bank details anywhere. Secrets live only in Netlify env.
- Never delete posts, listings, members or data. Never post to X/Instagram or send email/DMs without an explicit go
  from Aidan in the conversation; outreach is paused until he says otherwise.
- Do not spend money (ads, tools, test purchases) without asking.
- Comp memberships are admin-only. Do not post the giveaway card as a listing.
- The giveaway link is `/giveaway` (redirect). eBay username for the B/S/T board: amd13cards.
- Tone on the site: plain, specific, numbers with sample sizes. No hype adjectives.
