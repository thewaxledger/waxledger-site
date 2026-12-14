"""Add-only append: put cards that build.py produces and the board does not have yet on the board, and touch nothing
else (integrate.py's replace step would overwrite weekly-check numbers on same-day pulls). Usage: python3 append.py"""
import json, subprocess, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(os.path.dirname(HERE))
DATA = os.path.join(SITE, "netlify/lib/screen-data.mjs")
src = open(DATA).read(); head, body = src.split("export default ", 1)
cards = json.loads(body.strip().rstrip(";")); have = {c["id"] for c in cards}; order = max(c["order"] for c in cards)
new = json.loads(subprocess.check_output(["python3", os.path.join(HERE, "build.py")], stderr=subprocess.DEVNULL))
added = []
for n in new:
    if n["id"] in have: continue
    if not n["note"]: print("no note for", n["id"], file=sys.stderr); continue
    order += 1; n["order"] = order; cards.append(n); added.append(n["id"])
if added and "--dry" not in sys.argv:
    open(DATA, "w").write(head + "export default " + json.dumps(cards, ensure_ascii=False, separators=(",", ":")) + ";\n")
print("added", len(added), "total", len(cards)); [print(" ", a) for a in added]
