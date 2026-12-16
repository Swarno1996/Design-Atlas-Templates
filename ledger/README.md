# The templates as a ledger pack

`templates.design-ledger.json` holds the five pages of this repo as entries for a design ledger: the picture, the typefaces with their size, the motion, the colour, and what made each page work or fail on the way. Two are marked `unjudged`: they passed the check against their reference, and nobody has given them a verdict yet.

The ledger itself is part of the [Design Atlas](https://github.com/Swarno1996/Design-Atlas) skill: how it searches, mixes, checks, records and shares is in its [ledger/README.md](https://github.com/Swarno1996/Design-Atlas/blob/main/ledger/README.md).

## Import it

With Design Atlas installed, give Claude the file and say "import this into my design ledger". Claude shows what is new before anything changes. Or, in the Design Atlas folder:

```bash
python3 scripts/ledger.py import path/to/templates.design-ledger.json            # the plan
python3 scripts/ledger.py import path/to/templates.design-ledger.json --write
```

Importing it twice adds nothing, and `ledger.py forget "Design Atlas Templates"` takes it out again. The file is an ai-blueprint, so [Atlas Mapper](https://github.com/Swarno1996/Atlas-Mapper) can read it too.

## When a page is added or changed

Add it as a build with the tag `template` to the ledger it was made with, record the verdict, and write the pack again:

```bash
python3 scripts/ledger.py share --name "Design Atlas Templates" --for others --only builds --tag template --write templates.design-ledger.json
```
