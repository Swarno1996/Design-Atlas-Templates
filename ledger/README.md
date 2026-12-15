# The design ledger

What good sites really do with type, what our own builds taught, and a check to run before building. A model that starts from nothing draws the most likely page; this is the memory that stops it.

| File | Holds |
|---|---|
| `references.json` | Sites and templates: the picture, the typefaces, size as a share of the screen, weight, spacing, buttons, where the words sit, and why it works |
| `builds.json` | What was built here, what the person said about it, what to keep and what to avoid |
| `rules.json` | Rules drawn from both, each with the references that show it and the builds that broke it |
| `ledger.py` | `search`, `check`, `add`, `verdict`. Python, standard library only |
| `measure.js` | Paste it into the browser's console on a site to read its type as drawn |

## Before building

```bash
python3 ledger/ledger.py search "planetarium, night sky, dark, 3d"
```

It prints the closest references with their numbers, the middle of the plain ones, the expressive option, our builds with their verdicts, and the rules that apply. Then:

1. Set the real headline in two or three faces from that answer **over the real picture**. Put the closest reference beside them and look.
2. Write the choice as a plan, like [plan.example.json](plan.example.json).
3. Run `python3 ledger/ledger.py check plan.json`. It names every fault and the rule behind it. Fix them before building.

The check cannot see. A plan that holds still has to be looked at beside its references; the last line of the check asks what it was looked at beside.

## After showing it

```bash
python3 ledger/ledger.py add build build.json
python3 ledger/ledger.py verdict <build id> "liked" "what the person said, in one sentence"
```

Record the verdict in the person's words, the same day, good or bad. A rejected build is the most useful entry: add it to the `against` list of the rule it broke, or write the rule it shows is missing.

## Adding a reference

Open the site, paste `measure.js` into the console, copy the numbers, then say what the picture is, where the words sit and why the pairing works. `seen` says how it was read:

- `measured`: the numbers come from the browser.
- `by eye`: judged from a picture. Use it for direction, not for exact sizes. The typeface named is the closest match, not a fact.

Entries are facts and notes about public pages. No pictures, code or text are copied from them.
