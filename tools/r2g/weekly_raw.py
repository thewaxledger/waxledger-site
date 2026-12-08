"""Apply the eBay raw half of a weekly check to a board that already carries that week's PSA half.

Used when the raw reads finish after weekly.py has run (Dec 7, 2026: the pane dropped mid-loop, so weekly.py ran with
every eBay row marked skip and the reads were applied later). Re-running weekly.py on the checked board would lose the
"was X" verdict sentences, so this script only touches raw, under weekly.py's rules: 5+ sales, applied when the median
differs from the board by more than 10%, flagged (not applied) when it moves more than 2x either way. It rewrites the
"raw not re-read" part of that week's "Price check" sentence and corrects the verdict clause against the pre-check
verdict (the "was X" already in the sentence, or the verdict before this change).

Input: a {"ks": [total, n45, med, lo, hi, oldest, newest], "rows": [[boardId, ...], ...]} file as saved from the pane.
Usage: python3 weekly_raw.py weekly-2026-12-07-ebay-b.json 2026-12-07 [--dry]
"""
import json, os, sys, datetime, re
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(os.path.dirname(HERE))
DATA = os.path.join(SITE, "netlify/lib/screen-data.mjs")
sys.path.insert(0, HERE)
from weekly import verdict, money

def title(v): return v.title() if v != "FAIL" else "Fail"

def main():
    src = json.load(open(os.path.join(HERE, sys.argv[1]))); day = sys.argv[2]; dry = "--dry" in sys.argv
    nice = datetime.date.fromisoformat(day).strftime("%b ") + str(datetime.date.fromisoformat(day).day)
    ks = src["ks"]; rows = {r[0]: dict(zip(ks, r[1:])) for r in src["rows"] if not r[0].startswith("new:")}
    text = open(DATA).read(); head, body = text.split("export default ", 1)
    cards = json.loads(body.strip().rstrip(";"))
    changed = 0; moves = []; flagged = []; kept = 0; thin = 0; missing = 0
    for c in cards:
        e = rows.get(c["id"])
        if not e: continue
        m = re.search(r"Price check \(%s\): (.*?)(?= Verdict on these numbers: |$)" % re.escape(nice), c["note"])
        if not m or "raw not re-read" not in m.group(1): missing += 1; continue
        old = c["raw"]; new = e["med"]; n = e["n45"] or 0
        vm = re.search(r"Verdict on these numbers: (\w+) \(was (\w+)\)\. ?", c["note"])
        pre = vm.group(2).upper() if vm else verdict(c); before = verdict(c)
        if new is None or n < 5:
            part = "raw: only %d eBay sales in 45 days (board %s kept)" % (n, money(old)); thin += 1
        elif old and (new > 2 * old or new < old / 2):
            part = "raw read of %d eBay sales (median %s) flagged against the board's %s, not applied" % (n, money(new), money(old)); flagged.append((c["id"], new, old, n))
        elif old and abs(new - old) / old <= 0.10:
            part = "raw %d eBay sales, median %s (board %s kept)" % (n, money(new), money(old)); kept += 1
        else:
            part = "raw %d eBay sales, median %s (from %s)" % (n, money(new), money(old))
            c["raw"] = round(new * 100) / 100; c["asOf"] = day; changed += 1
        c["note"] = c["note"].replace("raw not re-read", part, 1)
        after = verdict(c)
        c["note"] = re.sub(r" ?Verdict on these numbers: \w+ \(was \w+\)\. ?", " ", c["note"]).strip()
        if after != pre: c["note"] += " Verdict on these numbers: %s (was %s)." % (title(after), title(pre))
        if after != before: moves.append((c["id"], before, after, "pre-check " + pre))
        c["note"] = re.sub(r"  +", " ", c["note"])
    print("rows", len(rows), "raw changed", changed, "kept", kept, "thin", thin, "flagged", len(flagged), "no sentence", missing, "verdict moves", len(moves))
    for mv in moves: print("MOVE", *mv)
    for f in flagged: print("FLAG", f[0], "median", f[1], "board", f[2], "n", f[3])
    if not dry:
        open(DATA, "w").write(head + "export default " + json.dumps(cards, ensure_ascii=False, separators=(",", ":")) + ";\n")
        print("written")

if __name__ == "__main__": main()
