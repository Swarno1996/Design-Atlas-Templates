# How good websites are made here

The way of working behind every plate, and the check each build passes before anyone sees it. Read it before building a new plate.

## What makes a page work

The plates that work all rest on something real: a simulated phenomenon (particles on springs, rain that acts as lenses), a real material (glass that bends light, plaster that takes shadow) or real form (modelled flowers, a grown tree). Pages that fail substitute something cheap for what should be made: a brightness map for sculpture, text in cubes for an object, a picture drawn in code for art. The substitute always shows.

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

Record the build and the person's verdict in the design ledger (Design Atlas, module 13), good or bad, part by part, the same day. Write the brief, the one line and the references into the plate's `README.md` and `REFERENCES.md`. Add any fix the check found to the list below.

## The check before showing

No build is shown until it passes this.

Before code:

1. **Reference.** There is a reference image, recording or site for the effect: the person's, or one found and named. No reference, no build: ask for one.
2. **One line.** What the page is made of, what scroll does, what the hand does. Where the person described it, use their words.
3. **What it is made of.** Name the material and form. Anything sculpted, grown or a product gets real 3D geometry or real pictures, never a brightness map or a stand in.
4. **The bar.** Name the plate it has to match in quality.
5. **Type.** Search the design ledger with the brief, set the real words in two or three faces over the real picture, and run its check on the choice. A typeface picked for its story, not by looking, is the fault to expect.
6. **Is it true there?** Ask of every effect whether it could happen in that place. Rain belongs on a shop window in the street, not on a window in space.

While building:

7. **Signature alone first.** Build only the effect, then stop.
8. **Side by side.** Put a screenshot of the effect next to the reference and next to the bar plate. Write down what matches and what does not. Fix it before building the rest of the page.

After:

9. **The whole page**, compared again at desktop and phone width, moving.

### Fixes the check has found

- Thin deformed petals read as paper: give petals thickness and round tips.
- A piece that starts behind a surface pops in at the end: start it as a flat imprint and let it swell.
- A point cloud on a solid shows its back through the gaps: put most points on the side the viewer sees.
- Floating dust drawn normally leaves dark specks on bright shapes: let it add light.
- Words over a busy picture get lost: lower the picture's own lights where the words stand, in the shader, instead of putting a dark box behind them.
- A horizon placed as a share of the width climbs into the headline on a squarer screen: hold it at one height for every screen shape.
- A scene that runs well on one machine stutters on another: time it on the visitor's kind of graphics card. First skip what is out of sight, then make still noise once as a texture, then work out glow at a quarter of the size.
- Dark materials vanish on a night backdrop: lift their darkest value.
- Fog meant to cover a whole site must cover its text too: paint the words into the scene behind the glass and keep the HTML in place, invisible, for links and screen readers.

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
