#!/usr/bin/env python3
"""The design ledger: what good sites really do with type, what our own builds taught, and a check before building.

  ledger.py search "planetarium, night sky, dark, 3d"   the closest references, builds and rules
  ledger.py check plan.json                                     does a type plan hold against them?
  ledger.py add reference|build|rule entry.json                 record one more
  ledger.py verdict <build id> "<verdict>" "<because>"          what the person said about a build
Standard library only.
"""
import json, re, sys
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
FILES = {"reference": "references.json", "build": "builds.json", "rule": "rules.json"}
NEED = {
    "reference": ["id", "name", "seen", "subject", "picture", "tags", "display", "body", "why"],
    "build": ["id", "what", "tags", "type", "verdict", "because", "keep", "avoid"],
    "rule": ["id", "rule", "applies", "evidence", "against"],
}
EXPRESSIVE = ("flared", "script", "serif", "handwriting", "machine", "pixel", "techno")


def load(kind):
    return json.loads((HERE / FILES[kind]).read_text(encoding="utf-8"))


def save(kind, rows):
    (HERE / FILES[kind]).write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def words(text):
    return {w.rstrip("s") for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 1}


def score(row, want):
    tags = {t.rstrip("s") for t in row.get("tags", [])}
    prose = words(" ".join(str(row.get(k, "")) for k in ("subject", "picture", "what")))
    return 2 * len(tags & want) + len((prose - tags) & want)


def closest(kind, want, n):
    ranked = sorted(((score(r, want), r) for r in load(kind)), key=lambda x: -x[0])
    return [(s, r) for s, r in ranked if s > 0][:n]


def expressive(kind):
    return any(k in kind for k in EXPRESSIVE)


def search(brief):
    want = words(brief)
    refs = [r for _, r in closest("reference", want, 6)]
    print("REFERENCES, closest first")
    for r in refs:
        d, b = r["display"], r["body"]
        size = f"{d['px']}px ({d['vw']}vw)" if d.get("px") else f"about {d['vw']}vw"
        print(f"  {r['id']} [{r['seen']}] {r['picture']}")
        print(f"     title: {d['face']}, {size}, weight {d['weight']}, spacing {d['track_em']}em, lines {d['line_height']}, {d['words']} words")
        print(f"     text: {b['face']}, weight {b['weight']}.  buttons: {r['buttons']}.  place: {r['place']}")
        print(f"     why: {r['why']}")
    plain = [r["display"] for r in refs if not expressive(r["display"]["kind"])]
    if plain:
        print(f"\nMIDDLE OF THE PLAIN ONES: {median(d['vw'] for d in plain):.1f}vw, weight {int(median(d['weight'] for d in plain))}, "
              f"spacing {median(d['track_em'] for d in plain):.3f}em, lines {median(d['line_height'] for d in plain):.2f}")
    for r in refs:
        if expressive(r["display"]["kind"]):
            print(f"EXPRESSIVE: {r['display']['kind']} ({r['id']}), {r['display']['words']} words, with {r['body']['kind']}")
    print("\nOUR BUILDS")
    for _, b in closest("build", want, 5):
        print(f"  {b['id']}: {b['verdict'].upper()}. {b['because']}" + (f" Keep: {b['keep']}." if b["keep"] else "") + (f" Avoid: {b['avoid']}." if b["avoid"] else ""))
    print("\nRULES")
    for r in load("rule"):
        if "*" in r["applies"] or {a.rstrip("s") for a in r["applies"]} & want:
            print(f"  {r['id']} {r['rule']}  (seen in {len(r['evidence'])}, broken by {len(r['against'])})")
    print("\nNext: set the real words in two or three faces over the real picture, put the closest reference beside them, look, then run check.")


def check(path):
    p = json.loads(Path(path).read_text(encoding="utf-8"))
    d, out = p["display"], []
    kind, n = d.get("kind", ""), d.get("words", 0)
    special = expressive(kind)
    lo, hi = 2.2, 9.0 if (special and n <= 4) or n <= 2 else 5.6

    def say(rule, ok, text):
        out.append(bool(ok))
        print(("  ok     " if ok else "  FAULT  ") + rule + "  " + text)

    say("T1", lo <= d["vw"] <= hi, f"title at {d['vw']}vw; references for this case sit between {lo} and {hi}")
    say("T1", 300 <= d["weight"] <= 500 or special, f"weight {d['weight']}")
    say("T1", -0.045 <= d.get("track_em", 0) <= 0.02, f"spacing {d.get('track_em', 0)}em")
    say("T2", not special or n <= 4, f"{n} words in {'an expressive' if special else 'a plain'} face")
    say("T3", not any(k in kind for k in ("techno", "pixel", "machine")) or "grid" in p.get("tags", []), f"kind of face: {kind}")
    say("T4", 95 <= d.get("stretch", 100) <= 112, f"letters at {d.get('stretch', 100)}% of their drawn width")
    say("T6", p.get("families", 1) <= 2, f"{p.get('families', 1)} families")
    say("T7", p.get("text_colours", 1) == 1, f"{p.get('text_colours', 1)} colours in the words of the title")
    say("B1", p.get("buttons", "plain") == "plain", f"buttons: {p.get('buttons', 'plain')}")
    for e in p.get("effects", []):
        say("S1", e.get("belongs"), f"{e['what']}: {e.get('belongs') or 'no reason it would be there'}")
    say("S3", p.get("seen_beside"), f"looked at beside: {p.get('seen_beside') or 'nothing yet'}")
    print("HOLDS" if all(out) else f"{out.count(False)} faults: fix them before building")
    return 0 if all(out) else 1


def add(kind, path):
    rows, row = load(kind), json.loads(Path(path).read_text(encoding="utf-8"))
    missing = [k for k in NEED[kind] if k not in row]
    if missing:
        sys.exit(f"missing: {', '.join(missing)}")
    rows = [r for r in rows if r["id"] != row["id"]] + [row]
    save(kind, rows)
    print(f"{kind} {row['id']} recorded, {len(rows)} in all")


def verdict(bid, word, because):
    rows = load("build")
    for r in rows:
        if r["id"] == bid:
            r["verdict"], r["because"] = word, because
            save("build", rows)
            return print(f"{bid}: {word}")
    sys.exit(f"no build called {bid}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if a[:1] == ["search"] and len(a) > 1: search(" ".join(a[1:]))
    elif a[:1] == ["check"] and len(a) == 2: sys.exit(check(a[1]))
    elif a[:1] == ["add"] and len(a) == 3 and a[1] in FILES: add(a[1], a[2])
    elif a[:1] == ["verdict"] and len(a) == 4: verdict(*a[1:])
    else: print(__doc__)
