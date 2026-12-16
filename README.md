# Design Atlas Templates

Website templates made with [Design Atlas](https://github.com/Swarno1996/Design-Atlas), and the recipe for making the next one.

![Five plates: a coloured crystal carousel, a particle planet, plaster flowers rising from a wall, a rainy shop window, a cherry tree made of pixels](assets/plates.jpg)

Design Atlas says every design starts from a reference point. Here the reference point is an **effect, named in a few words**: what the page is made of, what scrolling does, what the hand does. The subject says what the page is for. The effect is the core of the page, built as real animation, and it carries the subject's own pictures. Most of these effects are reveals, so they suit launching a product.

```text
the effect, in a few words  +  what the site is for  =  the page
```

Each plate is a folder: `index.html`, its fonts, a `README.md` with the brief that made it, and a `REFERENCES.md` that Design Atlas reads before changing anything.

## The plates

| | Effect | What it does | Built for |
|---|---|---|---|
| I | [Crystal Glass Spiral](templates/crystal-glass-spiral/) | One big twisted crystal, zoned in colour from violet to rose, in the middle of the page rises and sinks as you scroll. The pages hang round it on a glass ring and turn like a carousel, one to the front per scroll, swinging and settling. | a glass museum's exhibition |
| II | [Particle Scatter](templates/particle-scatter/) | Every picture is up to 32,000 particles. The cursor or a finger scatters them and they spring back; scrolling flies the cloud apart into the next picture. | a planetarium |
| III | [Bas-Relief](templates/bas-relief/) | The page is a plaster wall. Modelled roses, a peony garland and moths swell out of it like a filling mould as each section arrives, and lift toward the hand. | a plaster casting studio |
| IV | [Video Glass](templates/video-glass/) | The site is a shop window on a wet evening, and the page sits behind the glass with the shop: rain slides down as lenses and the mist hides the words until your hand wipes them clear. Scrolling walks along the window. | a perfumery's new scent |
| V | [Pixel Space](templates/pixel-space/) | A cherry tree in a misty wood, made of 30,000 pixels. Touch blows them away like petals into weightless dust that drifts home; scroll gathers them into cherries, a blossom and tree rings. | a night garden of old cherries |

| | | |
|---|---|---|
| ![Crystal Glass Spiral, moving](assets/clips/crystal-glass-spiral.gif) | ![Particle Scatter, moving](assets/clips/particle-scatter.gif) | ![Bas-Relief, moving](assets/clips/bas-relief.gif) |
| ![Video Glass, moving](assets/clips/video-glass.gif) | ![Pixel Space, moving](assets/clips/pixel-space.gif) | |

The clips were recorded in a browser without a graphics card, so they run slower and choppier than the pages do on a real screen.

Open them in a browser; the root `index.html` is a gallery. With GitHub Pages on (Settings, Pages, deploy from `main`) it is served at `https://swarno1996.github.io/Design-Atlas-Templates/`.

## Make a new one

1. Let Claude search your design ledger with the brief: it answers with measured references, what past builds taught and the rules that apply. These pages come as a [ledger pack](ledger/) you can add to it.
2. Read [METHOD.md](METHOD.md): the way of working, the check every build passes before it is shown, and how reveal pages for products are built.
3. Read [RECIPE.md](RECIPE.md). It has the brief card to fill in, the steps, and a worked example.
4. Pick or invent an effect: [LEXICON.md](LEXICON.md) lists the built effects and single words with the mechanisms they can become.
5. Or take a seed from [IDEAS.md](IDEAS.md): twenty combinations not built yet.
6. Give the filled brief card to Claude with Design Atlas installed.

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

## The design ledger

Building from nothing gives the most likely page. The design ledger is the memory that stops it: which typefaces held with which pictures, which motion and colour went with them, what was rejected and why. It is part of the [Design Atlas](https://github.com/Swarno1996/Design-Atlas) skill, so Claude can use it wherever the skill is installed.

This repo adds its five pages as a pack, [ledger/templates.design-ledger.json](ledger/templates.design-ledger.json): their type, motion, colour and what made them work. Give the file to Claude and say "import this into my design ledger", or:

```bash
python3 scripts/ledger.py import templates.design-ledger.json --write     # in the Design Atlas folder
python3 scripts/ledger.py search "planetarium, night sky, dark, 3d"
```

## Use a template

Copy its folder, and `vendor/three` with it for the plates (fix the path in the import map). Put your own things in: Bas-Relief and Pixel Space model theirs (flowers, a tree, cherries) in code near the top of the script, so swap in your own models or shapes; Crystal Glass draws its pane pictures at the top of the script, and any image can take their place. Replace everything marked `data-fill` (prices, hours, addresses are placeholders). Keep `REFERENCES.md` beside it, so the next change starts from the same reference point.

## How they were checked

- Each page was opened in Chrome at 1440 by 900 and 390 by 844, scrolled and driven with a pointer or touch: no console errors and no sideways scroll.
- Reduced motion keeps every page usable and drops the flight, sway and easing.
- The text is HTML over or beside the effect, so it can be read, selected and found by a screen reader. Video Glass paints a copy of that text behind the glass and keeps the HTML in place, invisible, for links, focus and screen readers; under reduced motion its mist stays thin so the page reads.
- three.js 0.187.0 is the only third party code. It was checked before use (exact version, no dependencies, installed with scripts off, npm audit 0 vulnerabilities) and is kept in `vendor/three` with its licence.
- The works named in each `REFERENCES.md` are where the idea started. Two were seen as screen recordings sent with the brief (a plaster wall site for Bas-Relief, a pixel tree site for Pixel Space); each build was put side by side with its recording before it was kept. Nothing was copied from them. The rest were not opened for these builds.
- No reviews, logos or customer numbers are invented. The subjects are made up, and each footer marks the page as a template whose facts are examples.

## Layout

```text
index.html            gallery of the plates
catalog.json          one table that the cards and the gallery are built from
METHOD.md             the way of working, the check before showing, reveal pages for products
RECIPE.md             the brief card and the steps
ledger/               the five pages as a design ledger pack, to import into Design Atlas
LEXICON.md            reference words and their mechanisms
IDEAS.md              combinations not built yet
templates/<name>/     index.html, README.md, REFERENCES.md, fonts/
vendor/three/         three.js 0.187.0, checked, with its licence
scripts/cards.py      writes each template's README.md and REFERENCES.md from catalog.json
assets/               screenshots, moving clips and the gallery's font
```

## Licence

MIT for the templates and docs. Fonts are under the SIL Open Font License 1.1; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
