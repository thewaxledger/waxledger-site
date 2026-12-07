# Wax Ledger: Dec 7–13 subscriber push (drafts; nothing posted or sent without Aidan's go)

Goal set Dec 6: 10 paid subscribers by Sunday Dec 13. Starting point: 1 paying Pro member (as of Nov 13), 2 newsletter
subscribers, 1 to 6 visitors a day. The Stripe Payment Links still have no trial (checked Dec 6: the annual page says
"$75.00 per year", no trial line), so the site still says "Subscribe", not "Try free".

Numbers in every post come from the board (netlify/lib/screen-data.mjs) with the site model: all-in = raw (eBay sold
median) + PSA fee ($39.99 Value when the 10 is at or under $500, $59.99 Standard above) + $10 shipping; a 10 sells at
80% of its 90-day PSA median, a 9 at 85%, both minus a 13% selling fee; weighted by the PSA pop gem rate. Each row says
its pull date. Rows older than Nov 12 should be refreshed before they go out.

Reddit rules in these subs: text posts, no link in the body, no "check out my site". The site comes up only if someone
asks in the comments ("I keep this on thewaxledger.com, the Grade/Fail board is free for the top three a day").

---

## 1. r/footballcardz · Mon Dec 7 evening or Tue Dec 8 morning

**Title:** I ran the grading math on the $2–$3 Rated Rookies everyone sends to PSA (Williams, Maye, Nix, Dart, Nacua). None of them pay. Here's the table, plus the three cheap-ish football cards that do.

Every month the "should I grade my Caleb Williams Donruss" question comes up, so here is the arithmetic with real numbers: PSA's own sales and pop report for the graded side, eBay sold for raw.

Method: all-in = raw + $39.99 PSA Value fee + $10 shipping. A 10 sells at 80% of the 90-day PSA median, a 9 at 85%, both minus 13% selling fees. Expected profit = gem rate × the 10 outcome + (1 – gem rate) × the 9 outcome, minus all-in. Gem rate is 10s divided by everything PSA has graded of that card.

**The ones that don't pay**

| Card | Raw (eBay sold) | PSA 9 | PSA 10 | PSA 10 sales, 90d | Gem rate | Expected profit per card |
|---|---|---|---|---|---|---|
| Caleb Williams 2024 Donruss #327 RR | $2.99 (93 sales) | $28.50 | $125 | 104 | 38% | –$7 |
| Drake Maye 2024 Donruss Optic #229 RR | $3 | $19 | $93 | 101 | 36% | –$21 |
| Jaxson Dart 2025 Prizm #332 base | $1.72 | $21.50 | $103 | 28 | 23% | –$23 |
| Drake Maye 2024 Donruss #379 RR | $2 (59 sales) | $16 | $67 | 114 | 44% | –$25 |
| Bo Nix 2024 Donruss Optic #209 RR | $1.50 | $17.50 | $68 | 29 | 37% | –$26 |
| Puka Nacua 2023 Prizm #357 base | $2 | $20 | $56 | 27 | 41% | –$27 |

Williams is the closest: a $125 ten with the latest sale at $141. If the 10 holds $140 it turns positive by a few dollars, which is still a coin-flip on a 38% gem rate for a $3 card. Maye's Donruss base loses money even when it gems: a $67 ten nets $47 after the haircut and fees against $52 all-in.

**The ones that do**

| Card | Raw | PSA 9 | PSA 10 | PSA 10 sales, 90d | Gem rate | Expected profit per card |
|---|---|---|---|---|---|---|
| Jaxson Dart 2025 Prizm #332 Silver | $64 (183 sales) | $86 | $605 | 81 | 39% | +$68 |
| Josh Allen 2018 Donruss #304 RR | $150 | $213.50 | $458 | 332 | 56% | +$48 |
| Dak Prescott 2016 Prizm #231 Silver | $67.50 | $99.50 | $287.50 | 61 | 66% | +$40 |

The pattern is the same every time: a base card whose PSA 9 is a $20 card can't carry a $50 grading cost, however liquid the 10 is. The cards that pay are the ones where the 9 alone gets most of your money back (Allen's 9 is $213 on $200 all-in) or the 10 is 8–10× raw with a real gem rate (Dart Silver).

Pulled Nov 12 to Dec 6; PSA's sales endpoint, pop report and eBay sold listings. Not advice, arithmetic. Happy to run any card in the comments.

---

## 2. r/baseballcards · Tue Dec 8 (the day before Chrome Update Baseball)

**Hold until refreshed:** the Topps #700, Update HMT1 and Update US1 rows are Oct 12–15 pulls; re-pull them (and the
2018 Bowman Chrome #1 raw on eBay) before posting. Specs: Topps #700 see psa-2.json, HMT1 2659442, US1 2653373(US285?)
check meta, Chrome #150 base 2615447, Refractor 2618779, Bowman Chrome #1 2641967.

**Title:** Six Ohtani rookies, ranked by what grading them actually returns (PSA sales + pop, eBay raw). The Chrome Refractor is the one; the $120 Update card barely clears.

| Card | Raw | PSA 9 | PSA 10 | PSA 10 sales, 90d | Gem rate | Expected profit per card | Pulled |
|---|---|---|---|---|---|---|---|
| 2018 Topps Chrome #150 Refractor | $2,025 | $2,575 | $4,202 | 84 | 67% | +$496 | Nov 17 |
| 2018 Bowman Chrome #1 | $1,750 | $1,400 | $4,042 | 190 | 54% | +$173 | Nov 18 |
| 2018 Topps #700 | $109 | $224 | $740 | 242 | 44% | +$141 | Oct 15 |
| 2018 Topps Chrome Update HMT1 | $275 | $330 | $910 | 218 | 61% | +$136 | Oct 15 |
| 2018 Topps Chrome #150 base | $461 | $600 | $955 | 510 | 86% | +$103 | Nov 1 |
| 2018 Topps Update US1 | $120 | $178 | $495 | 383 | 55% | +$79 | Oct 12 |

Talking points: the Refractor's 67% gem rate on a $4,200 ten is the best risk-adjusted number on the whole board; the
Chrome base has the highest gem rate in the hobby (86%) and 510 PSA 10 sales in 90 days, so it is the liquid one; the
Bowman Chrome #1 is the one where a 9 ($1,400) sells under raw ($1,750), so a miss costs $785.

---

## 3. r/basketballcards · Thu Dec 10 (Hoops release day; Flagg after the 38-point Cup game)

**Hold until the Dec 6 Flagg / Harper pulls are on the board** (the Chrome #251 base and Refractor and Harper #252
Refractor were re-pulled Dec 6; integrate them first, then fill the table from the board).

**Title:** Flagg is the most-graded card in the hobby and the base barely pays. Every Flagg rookie on PSA's books, ranked by expected profit (PSA sales + pop, eBay raw).

Rows: Chrome #251 Refractor, Chrome #251 X-Fractor (+$71, Nov 17), Chrome #251 base, Topps #201 base (–$20, Dec 6:
911 PSA 10 sales at $99, 32% gem), Bowman Chrome University #16 base (–$18, Dec 6), Topps Now Draft D-1 (–$15, Dec 6,
81% gem but a $64 ten), BCU #16 Refractor (fails liquidity, 8 sales). The line that carries the post: "PSA has graded
46,908 copies of the $4 Topps base; 15,235 are 10s and the 10 is a $99 card. Grading it loses $20 a copy on average."

---

## 4. X (@thewaxledger), one a day, image from tools/social/make.py

- Mon: Williams Donruss #327 "–$7" image. Text: "Caleb Williams 2024 Donruss #327: $2.99 raw, $125 PSA 10, 104 sold in 90 days, 38% gem. Grade it and you lose $7 a card on average. The math, with every number sourced: thewaxledger.com/grade/williams-2024-panini-donruss-327-rated/"
- Tue: Ohtani Chrome Refractor "+$496". Text: "The best grading bet on our board: Ohtani 2018 Topps Chrome #150 Refractor. $2,025 raw, $4,202 PSA 10 (84 sales/90d), 67% gem. +$496 expected per card. Source numbers: thewaxledger.com/grade/ohtani-2018-topps-chrome-150-refractor/"
- Wed (Chrome Update Baseball day): Chrome Update box prices from eBay sold once they exist (read in the morning).
- Thu (Hoops day): Flagg table image (after the refresh).
- Fri: "Raw-to-Gem Friday" issue goes out; X post with the week's three biggest movers.
- Sat: Bowman U Signature a week on: box median and the first Manning autograph if one sells.

Each tweet ends with the free /grade/ link for that card, never the membership page; the page itself sells Pro.

---

## 5. Newsletter issue (Fri Dec 11) · 2 subscribers, so it is a template more than a channel this week

Subject: Raw-to-Gem Friday: the $3 Rated Rookies that lose money, the Ohtani that makes it

Body: the two tables above, trimmed to five rows each, one line per row on why; "reply with any card and I'll run it";
the free /grade/ link; Pro $8 / $75 (and "7 days free" once the Stripe trial is on). The Nov 17 admin test send failed
(sendMail threw), so a test to the admin has to arrive before this goes to the list.

---

## What only Aidan can do (each one moves conversion more than any post)

1. Turn on a 7-day free trial on both Stripe Payment Links (Dashboard → Payment Links → edit → "Free trial"), then say
   so: `python3 tools/trial-copy.py` changes every "Subscribe" to "Try Pro free for 7 days" and the Reddit replies can
   say "free for a week" instead of "$8".
2. Fix the newsletter sender: check SMTP_HOST / SMTP_USER / SMTP_PASS in Netlify env against the privateemail.com
   mailbox, then run the admin "test to me" on the B/S/T tab. Until it arrives, the newsletter can't send.
3. Give the go on the posts above (or a blanket go for the week's Reddit and X posts in this format). With the go, the
   Reddit and X posts can go out from the browser pane as on Nov 17.
4. Optional, 2 minutes: the Stripe product description still says "the grading Screener"; the tab is now the
   Raw-to-Gem Calculator.
