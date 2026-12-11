# Design Atlas Templates

Website templates made with [Design Atlas](https://github.com/Swarno1996/Design-Atlas), and the recipe for making the next one.

![Six plates: a watch repair bench, a cast museum, a coworking floor, a cinema, a bindery, an apiary](assets/plates.jpg)

Design Atlas says every design starts from a reference point: what the site is for, plus words and works to build from. This repo shows what that produces. Each template is one subject crossed with one reference word, and the signature sits where they meet:

```text
what the subject does  x  what the word can do  =  the signature
```

Every template is a single folder you can copy: one `index.html`, its fonts, a `README.md` with the brief that made it, and a `REFERENCES.md` that Design Atlas reads before changing anything. No build step and no third party code.

## The plates

| | Template | Words | Subject | Mode | Signature |
|---|---|---|---|---|---|
| I | [Hairspring](templates/hairspring/) | crystal, glass, spiral | a watch repair bench | Persuade | a hairspring breathing under a refracting crystal |
| II | [Cast Hall](templates/cast-hall/) | bas-relief | a museum of plaster casts | Persuade | a carved frieze lit by raking light that follows the opening hours |
| III | [Pixel Desk](templates/pixel-desk/) | pixel, space | a coworking floor | Persuade with a tool | a pixel floor plan where every desk is a button you book |
| IV | [Projection Room](templates/projection-room/) | video, glass | a one screen cinema | Persuade | a projector beam that lands on the showing you choose |
| V | [Endpaper](templates/endpaper/) | marbling, size bath, comb | a bindery | Persuade | live marbling that becomes your notebook's endpaper |
| VI | [Apiary](templates/apiary/) | wax frame, hive scale, linden flow | a beekeeping cooperative | Operate | hives drawn as frames filled from their own weight |

Open them in a browser: the root `index.html` is a gallery of all plates. With GitHub Pages switched on for this repo (Settings, Pages, deploy from `main`), it is served at `https://swarno1996.github.io/Design-Atlas-Templates/`.

## Make a new one

1. Read [RECIPE.md](RECIPE.md). It has the brief card to fill in, the steps, and a worked example.
2. Pick words from [LEXICON.md](LEXICON.md), where each word is listed with the mechanisms it can become and the paint to avoid.
3. Or take a seed from [IDEAS.md](IDEAS.md): twenty combinations not built yet.
4. Give the filled brief card to Claude with Design Atlas installed.

The brief card, short form:

```text
Build: a [mode] for [subject], so that [who] can [the one job].
Keep: [what to keep, or "nothing, new build"]
Words: [three to five]. From the subject: [two or three of its own materials].
Works: [real things to study]
Anchor: [where a word meets what the subject does]
Not this: [the first design anyone would make]
Must have: [sections, facts, states]
Floor: [constraints]
```

## Use a template

Copy its folder. Replace everything marked `data-fill` (prices, hours, addresses and example data are placeholders). Change the tokens at the top of the file; they are named after the subject's materials. Keep `REFERENCES.md` beside it, so the next change starts from the same reference point.

## How they were checked

- Each page was opened in Chrome at 1440 by 900 and 390 by 844: no console errors and no sideways scroll at either width.
- Every animated signature has a still state for reduced motion, and the ones that run on their own can be paused or stop when off screen.
- Drawings sit over real buttons and form controls; status never depends on colour alone.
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
scripts/cards.py      writes each template's README.md and REFERENCES.md from catalog.json
assets/               screenshots and the gallery's font
```

## Licence

MIT for the templates and docs. Fonts are under the SIL Open Font License 1.1; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
