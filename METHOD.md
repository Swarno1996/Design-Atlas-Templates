# How good websites are made here

This repo did not start good. The first pages were still and dull, and one of the second round looked ugly. This page records what went wrong, what changed, and the way of working that now produces pages people want to touch. Read [LEARNINGS.md](LEARNINGS.md) first: it holds the honest diagnosis and **the gate** every build passes before it is shown.

## What went wrong, in order

| Version | What was built | What was wrong | What it taught |
|---|---|---|---|
| 0.1 | Six pages, each a business crossed with a reference word used as a quiet metaphor (a watch shop with a hairspring, a cast museum with raking light) | The words were read as moods. The pages were still, with one small effect in the hero. They looked like every other template | The words name **the effect**. The effect is the page |
| 0.2 | Three effects built as real animation | Crystal Glass Spiral and Particle Scatter worked. Bas-Relief looked ugly: a tiled crackle pattern over the whole screen, pictures drawn in code, a blobby trail | Use **real pictures**. Keep the covering surface **plain**. A revealed picture must look like the picture |
| 0.3 | Bas-Relief rebuilt over public domain paintings; Crystal Glass made a central crystal with a carousel; Video Glass and Pixel Space added | Bas-Relief was "not improving": a brightness height map over a picture is not sculpture. Pixel Space was text in cubes, generated looking. Video Glass misted only the scene, not the site | Change **only what was disliked**: Crystal kept its look and changed its structure |
| 0.4 | Built against reference recordings he sent: Bas-Relief as modelled plaster flowers rising from a wall; Pixel Space as a 3D cherry tree of pixels; Video Glass misting the whole site; Crystal given colour | | **Build from a reference, model real form, and compare side by side before showing** (LEARNINGS.md) |

## The way of working

### 1. Take the words as an effect, and say it back in one line

The person names an effect in a few words: crystal glass spiral, particle scatter, bas-relief, video glass, pixel space. Before building, say back in one line what it does, in three parts:

- **What you see.** What the page is made of.
- **What scroll does.** How moving down the page changes it.
- **What the hand does.** How it answers a cursor or a finger.

If any part is a guess, ask. The person's own description beats any reading of the words: "a painting under a white sheet that comes alive in 3D where you hover" is a spec; "bas-relief" alone was not.

### 2. Make the effect the core of the page

The effect fills the screen and runs through every section. It is not a hero ornament with ordinary sections under it. Text sits in HTML over or beside it, so it stays readable and accessible.

### 3. Use real pictures

Pictures drawn in code look generated; anything sculpted or modelled gets real 3D geometry, never a brightness height map. Use, in this order: the person's own photographs or footage; public domain works (paintings by painters dead for more than seventy years, published before 1929); licensed images. For products, render the product itself in 3D. Record where each picture comes from next to it.

### 4. Build the effect alone, then make it feel physical

Build the hard part by itself first and look at it moving. What makes it feel real rather than generated:

- **Physics, not tweens**: springs and damping, things that swing and settle.
- **Material**: refraction, gloss, relief, mist, light that comes from somewhere.
- **Memory**: the hand leaves a mark that heals (the sheet settles back, the mist returns, the particles go home).
- **Scroll as travel**: scrolling moves you through the effect, eased.
- **Plain surfaces**: no texture or pattern the person did not ask for.

### 5. Look at it the way a person will

Open it in a real browser at desktop and phone width. Scroll it, move a pointer across it, use touch. Take stills while it moves, and short clips where a still cannot show it. Check the console. A page that only looks right in a still has not been checked.

### 6. Show it early, take the feedback precisely

Show the first effect before building the rest. When feedback comes, change what was disliked and keep what was liked: its look, palette, materials and pictures. One clean rebuild of the disliked part, not a new concept for everything.

### 7. Record it

Write the brief, the one line and the references into the plate's `README.md` and `REFERENCES.md`, and add what was learned to this page.

## Product reveal pages

Most of these effects are reveals: something is hidden and the visitor uncovers it. That makes them good for launching a product.

| Effect | How the product is revealed |
|---|---|
| Bas-Relief | The product's picture waits under a white sheet; the visitor lifts it with the hand |
| Video Glass | The product stands under a spotlight behind a rainy, misted shop window; the visitor wipes the glass |
| Pixel Space | Loose pixels gather into the product's name, its hero and its price; the hand flips them to a second message |
| Particle Scatter | The product forms out of a cloud of particles and can be scattered and re-formed |
| Crystal Glass Spiral | The products turn round a central crystal like a carousel, one to the front per scroll |

A reveal page has four parts: the **tease** (the hidden product and one line of why), the **reveal** (the effect, which the visitor drives), the **detail** (what it is, what it costs, what is in it) and the **action** (reserve, pre-order, buy, visit). Keep the action in plain HTML, always reachable, never hidden behind the effect.

## Checks that never change

- Third party code only after checking: exact version, no install scripts, no unexpected dependencies, `npm audit`, kept in `vendor/` with its licence.
- No invented reviews, logos or numbers; example facts are marked `data-fill`.
- Reduced motion keeps every page usable.
- Phones get the effect too, lighter.
