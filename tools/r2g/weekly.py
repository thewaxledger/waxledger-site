"""Weekly price check for every card on the Raw-to-Gem board (Aidan's ask, Dec 7, 2026: reconfirm raw, PSA 10 and
PSA 9 for everything once a week).

Input: tools/r2g/weekly-<date>.json = {"asOf": "2026-12-07", "psa": {boardId: {n10, avg10, latest10, min10, max10, n9,
avg9, pop10, pop9, pop8, popTotal, specId, desc?, err?}}, "ebay": {boardId: {n45, med, lo, hi, oldest, newest, q,
err?|skip?}}}, written from the browser pane (PSA: getPriceSummary + getPopulationSummary per spec, cheap calls that
do not hit the sales-page rate limit; eBay: sold listings, raw only, newest 240, last 45 days, graded / parallel titles
excluded by title).

What it changes, per card, and only when the new figure is real:
  psa10  <- PSA's 90-day average of PSA 10 sales when it differs from the board by more than 10% and the card has 3+
            sales; a move of more than 2x either way is flagged for review instead of applied (an outlier or a wrong
            spec). The board's figure is otherwise a median of the newest 50 sales from a full pull; the average is the
            weekly stand-in and the note says which one the number is.
  psa9   <- the 90-day average of PSA 9 sales on the same rule.
  raw    <- the eBay sold median of the last 45 days when 5+ sales were read and it differs by more than 10%; more than
            2x either way is flagged.
  psa10Sales90, pop10, pop9, popTotal <- always, from PSA.
  asOf   <- the check date whenever any of the above changed; conf stays as it was.
The note gets one "Price check (<date>): ..." sentence; a sentence from an earlier check is replaced, so the note does
not grow week by week. When the verdict moves (the model is re-run before and after), the sentence says so.
Usage: python3 weekly.py weekly-2026-12-07.json [--dry]
"""
import json, os, sys, datetime, re
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(os.path.dirname(HERE))
DATA = os.path.join(SITE, "netlify/lib/screen-data.mjs")
A = dict(fee=39.99, feeHigh=59.99, feeCap=500, ship=10, sellFee=.13, haircut=.20, missReal=.85, assumedGem=.35, minSales=25, minMargin=.10)

def verdict(c):
    if c["raw"] is None or c["psa10"] is None or c["psa9"] is None: return "NODATA"
    gem = c["pop10"] / c["popTotal"] if c.get("pop10") and c.get("popTotal") else A["assumedGem"]
    fee = A["feeHigh"] if c["psa10"] > A["feeCap"] else A["fee"]; allIn = c["raw"] + fee + A["ship"]
    net10 = c["psa10"] * (1 - A["haircut"]) * (1 - A["sellFee"]); netMiss = c["psa9"] * A["missReal"] * (1 - A["sellFee"])
    ev = gem * net10 + (1 - gem) * netMiss; profit = ev - allIn
    be = (allIn - netMiss) / (net10 - netMiss) if net10 != netMiss else None
    if c.get("compType") != "Real": return "SKIP"
    n = c.get("psa10Sales90") or 0
    if n < A["minSales"] and not c.get("waiveSales"): return "THIN" if n >= 10 and profit > 0 and c.get("pop10") else "FAIL"
    if profit <= 0: return "FAIL"
    if be is None or gem - be < A["minMargin"]: return "MARGINAL"
    return "GRADE"

def money(x):
    return ("$%s" % format(x, ",.2f")) if x < 20 else ("$%s" % format(x, ",.0f"))

def main():
    src = json.load(open(os.path.join(HERE, sys.argv[1]))); dry = "--dry" in sys.argv
    day = src["asOf"]; nice = datetime.date.fromisoformat(day).strftime("%b ") + str(datetime.date.fromisoformat(day).day)
    text = open(DATA).read(); head, body = text.split("export default ", 1)
    cards = json.loads(body.strip().rstrip(";"))
    changed = flags = 0; moves = []; flagged = []
    for c in cards:
        p = src["psa"].get(c["id"]) or {}; e = src["ebay"].get(c["id"]) or {}
        if p.get("err") or p.get("n10") is None: flagged.append((c["id"], "psa: " + str(p.get("err") or "no data"))); continue
        before = verdict(c); parts = []; moved = False
        def apply(field, new, n, minN, label):
            nonlocal moved
            old = c.get(field)
            if new is None or n < minN: parts.append("%s %s (%s)" % (label, "n/a" if new is None else money(new), "kept" if old is not None else "none")); return
            if old and (new > 2 * old or new < old / 2):
                flagged.append((c["id"], "%s %s vs board %s" % (label, money(new), money(old)))); parts.append("%s %s flagged against the board's %s" % (label, money(new), money(old))); return
            if old and abs(new - old) / old <= 0.10:
                parts.append("%s %s (board %s kept)" % (label, money(new), money(old))); return
            c[field] = round(new * 100) / 100; moved = True
            parts.append("%s %s (from %s)" % (label, money(new), money(old) if old is not None else "none"))
        apply("psa10", p.get("avg10"), p.get("n10") or 0, 3, "PSA 10 90-day average")
        apply("psa9", p.get("avg9"), p.get("n9") or 0, 3, "PSA 9 average")
        if e.get("med") is not None and not e.get("err") and not e.get("skip"):
            apply("raw", e.get("med"), e.get("n45") or 0, 5, "raw %d eBay sales, median" % (e.get("n45") or 0))
        elif e.get("skip"): parts.append("raw not re-read")
        else: parts.append("raw: no eBay read (%s)" % (e.get("err") or "no sales matched"))
        for k, v in (("psa10Sales90", p.get("n10")), ("pop10", p.get("pop10")), ("pop9", p.get("pop9")), ("popTotal", p.get("popTotal"))):
            if v is not None and c.get(k) != v: c[k] = v; moved = True
        after = verdict(c)
        sent = "Price check (%s): PSA 10 %s sales/90d, %s; %s. " % (nice, "{:,}".format(p.get("n10") or 0), "; ".join(parts[:1]), "; ".join(parts[1:]))
        if after != before: sent += "Verdict on these numbers: %s (was %s). " % (after.title() if after != "FAIL" else "Fail", before.title() if before != "FAIL" else "Fail"); moves.append((c["id"], before, after))
        c["note"] = re.sub(r" ?Price check \([A-Z][a-z]{2} \d{1,2}\): .*?\.(?=\s|$)(?: Verdict on these numbers: .*?\)\.(?=\s|$))?", "", c["note"]).rstrip()  # the whole sentence, dollar decimals included (the old pattern stopped at the first capital)
        c["note"] = (c["note"] + " " + sent).strip()
        if moved: c["asOf"] = day; changed += 1
        if "weekly price check" not in c["src"]: c["src"] += "; weekly price check (PSA price summary + pop, eBay sold raw) from %s" % nice
        else: c["src"] = re.sub(r"weekly price check \(PSA price summary \+ pop, eBay sold raw\) from [A-Z][a-z]{2} \d{1,2}", "weekly price check (PSA price summary + pop, eBay sold raw) from %s" % nice, c["src"])
    print("cards", len(cards), "with number changes", changed, "verdict moves", len(moves), "flagged", len(flagged))
    for m in moves: print("MOVE", *m)
    for f in flagged: print("FLAG", *f)
    if not dry:
        head = re.sub(r"checked [A-Z][a-z]+ \d+, 2026", "checked %s, 2026" % nice, head)
        open(DATA, "w").write(head + "export default " + json.dumps(cards, ensure_ascii=False, separators=(",", ":")) + ";\n")
        scr = os.path.join(SITE, "netlify/functions/screener.mjs")
        scr_src = open(scr).read()  # read first: open(scr, "w") truncates the file before its argument is evaluated
        open(scr, "w").write(re.sub(r'asOf: "\d{4}-\d\d-\d\d"', 'asOf: "%s"' % day, scr_src))
        print("written")

if __name__ == "__main__": main()
