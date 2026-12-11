# Design Atlas Templates

Website templates made with [Design Atlas](https://github.com/Swarno1996/Design-Atlas), and the recipe for making the next one.

![Three plates: a crystal glass spiral, a particle planet, a ceramic relief](assets/plates.jpg)

Design Atlas says every design starts from a reference point. Here the reference point is an **effect, named in a few words**: what the page is made of, what scrolling does, what the hand does. The subject says what the page is for. The effect is the core of the page, built as real animation, and it carries the subject's own pictures.

```text
the effect, in a few words  +  what the site is for  =  the page
```

Each plate is a folder: `index.html`, its fonts, a `README.md` with the brief that made it, and a `REFERENCES.md` that Design Atlas reads before changing anything.

## The plates

| | Effect | What it does | Built for |
|---|---|---|---|
| I | [Crystal Glass Spiral](templates/crystal-glass-spiral/) | A refracting glass helix runs down the page. Scroll turns it and lowers your eye; every section hangs from it as a glass pane on two wires, swings round to face you, sways and settles. | a glass museum's exhibition |
| II | [Particle Scatter](templates/particle-scatter/) | Every picture is up to 32,000 particles. The cursor or a finger scatters them and they spring back; scrolling flies the cloud apart into the next picture. | a planetarium |
| III | [Bas-Relief](templates/bas-relief/) | The page is one glazed porcelain screen. Moving across it raises the hidden picture through the glaze as glossy 3D relief, and the glaze heals behind you. | a porcelain studio |

Open them in a browser; the root `index.html` is a gallery. With GitHub Pages on (Settings, Pages, deploy from `main`) it is served at `https://swarno1996.github.io/Design-Atlas-Templates/`.

The four pages from 0.1 (Pixel Desk, Projection Room, Endpaper, Apiary) are kept as **earlier studies**: built before the effect first method, for reference rather than as examples to follow.

## Make a new one

1. Read [RECIPE.md](RECIPE.md). It has the brief card to fill in, the steps, and a worked example.
2. Pick or invent an effect: [LEXICON.md](LEXICON.md) lists the built effects and single words with the mechanisms they can become.
3. Or take a seed from [IDEAS.md](IDEAS.md): twenty combinations not built yet.
4. Give the filled brief card to Claude with Design Atlas installed.

The brief card, short form:

```text
Build: a [mode] page for [subject], so that [who] can [the one job].
Keep: [what to keep, or "nothing, new build"]
Effect: [the words]. [What you see; what scroll does; what the hand does.]
Works: [real things to study]
Not this: [the first design anyone would make]
Must have: [sections, facts, actions]
Floor: [constraints]
```

## Use a template

Copy its folder, and `vendor/three` with it for the plates (fix the path in the import map). Replace the pictures: they are painted in code at the top of each script, and any image can take their place. Replace everything marked `data-fill` (prices, hours, addresses are placeholders). Keep `REFERENCES.md` beside it, so the next change starts from the same reference point.

## How they were checked

- Each page was opened in Chrome at 1440 by 900 and 390 by 844, scrolled and driven with a pointer or touch: no console errors and no sideways scroll.
- Reduced motion keeps every page usable and drops the flight, sway and easing.
- The text is HTML over or beside the effect, so it can be read, selected and found by a screen reader.
- three.js 0.187.0 is the only third party code. It was checked before use (exact version, no dependencies, installed with scripts off, npm audit 0 vulnerabilities) and is kept in `vendor/three` with its licence.
- The works named in each `REFERENCES.md` are where the idea started; they were not opened in a browser for these builds.
- No reviews, logos or customer numbers are invented. The subjects are made up, and each footer marks the page as a template whose facts are examples.

## Layout

```text
index.html            gallery of the plates
catalog.json          one table that the cards and the gallery are built from
RECIPE.md             the method and the brief card
LEXICON.md            reference words and their mechanisms
IDEAS.md              combinations not built yet
templates/<name>/     index.html, README.md, REFERENCES.md, fonts/
vendor/three/         three.js 0.187.0, checked, with its licence
scripts/cards.py      writes each template's README.md and REFERENCES.md from catalog.json
assets/               screenshots and the gallery's font
```

## Licence

MIT for the templates and docs. Fonts are under the SIL Open Font License 1.1; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
