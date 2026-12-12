# Learnings: why some plates worked and others were rubbish

Read this before building anything in this repo. It is the record of what produced good pages, what produced rubbish, and why, so the next build starts from the learning and not from a guess. Every build ends by adding to it.

## The honest diagnosis

Three rounds in, the liked and disliked plates split cleanly.

| Liked | Why it worked |
|---|---|
| Particle Scatter (the planet) | A real physical model: tens of thousands of points, a spring home, a push from the hand. The richness comes from the physics, not from drawing |
| Crystal Glass Spiral | Real glass: refraction, dispersion, reflections of a lit room. Panes on springs that swing and settle. Material and physics again |
| Video Glass, the rain | A real phenomenon simulated: drops that slide and act as lenses, mist, a hand that wipes. You recognise it because it behaves like rain |

| Disliked | Why it failed |
|---|---|
| 0.1, all six | Words read as moods; still pages with an ornament |
| Bas-Relief, three times | The look depends on sculpted form (flowers in plaster). I had none, so I faked depth from the brightness of a picture. Brightness is not shape: it looks like smeared paint or a blob, never like sculpture |
| Pixel Space | The look depends on a beautiful object. I used plain text and cubes because they were quick to code. Quick to code is not the same as worth looking at |

The pattern behind every failure:

1. **Building from words instead of a reference.** When the person gave pictures (Immersive Garden, the Saltmere tree), the target was obvious. When I worked from words alone, I filled the gap with the most probable thing, which is what makes work look generated.
2. **Faking what needs to be made.** Where a page needs authored form (sculpture, a tree, a product), I substituted something cheap (a brightness height map, text as cubes). The substitute is always visible.
3. **Judging done by "it runs".** No console errors and an effect on screen is the floor, not the bar. The bar is: does it look like the reference, and is it at least as good as our best plate?
4. **Never putting the result next to the reference.** Each build was shown without being compared with what it was meant to be, or with the plates that were liked.
5. **Too many builds at once.** Several plates per round meant each got less looking at.

## The gate: no build without passing it

Before code:

1. **Reference.** There is a reference image or site for the effect: the person's, or one found and named. No reference, no build: ask for one.
2. **One line.** Write what the page is made of, what scroll does, what the hand does. Where the person described it, use their words.
3. **What it needs to be made of.** Name the material and form. If it needs sculpture, a tree, a product: it gets real 3D geometry or real pictures, never a brightness map or a stand in.
4. **The bar.** Name the liked plate it has to match in quality.

While building:

5. **Signature alone first.** Build only the effect, then stop.
6. **Side by side.** Put a screenshot of the effect next to the reference and next to the bar plate. Write down, in one line each, what matches and what does not. Fix or stop. Do not build the rest of the page on a signature that fails this.

After:

7. **Compare again with the whole page**, at desktop and phone width, moving.
8. **Record** here what worked and what did not, in one line each.

This gate costs a few screenshots. Skipping it cost three rebuilds of the same plate.

## What works, kept as rules

- **Simulate, do not draw.** Physics (springs, refraction, fluid, particles, light) gives the richness. Drawn imitations do not.
- **Real material.** Glass that bends light, plaster that takes shadow, paint that has thickness.
- **Real form.** Modelled geometry for anything sculpted or grown.
- **The hand leaves a mark that heals.** The planet re-forms, the mist returns, the relief sinks back.
- **Keep what was liked.** On feedback, change only the disliked part.

## Log

| Date | Plate | Result | Learning |
|---|---|---|---|
| 11 Dec | 0.1, six plates | rejected | words are effects, not moods |
| 11 Dec | Particle Scatter | liked | physics carries it |
| 11 Dec | Crystal Glass Spiral | liked | real glass and springs |
| 11 Dec | Bas-Relief 0.2 | rejected | pattern over the screen, code drawn pictures |
| 11 Dec | Bas-Relief 0.3 | rejected, "not improving" | brightness is not sculpture; the reference was white plaster flowers rising from the mould |
| 11 Dec | Video Glass | liked, change asked | the fog and drops should cover the website itself, and the hand clears them |
| 11 Dec | Pixel Space | rejected as slop | text as cubes is quick, not beautiful; the reference was a blossoming tree that turns to pixels |
| 12 Dec | Bas-Relief 0.4, gate | three fails, then passed | first side by side: flowers off screen; second: thin, faceted petals read as paper; third: pieces popped in at the end instead of rising. Fixed with thick rounded petals, a low side light, a trowelled grey wall, and a swell from a flat imprint |
| 12 Dec | Pixel Space 0.4, gate | two fails, then passed | bark and stone too dark to read and flat cartoon pines; dark specks on the cherries came from dark dust drawn over them, fixed by making the dust add light |
| 12 Dec | Video Glass 0.4 | built | the page's words painted behind the glass so drops bend them and mist hides them; the HTML stays for reading and links |
| 12 Dec | Crystal 0.4 | built | colour zoning alone looked muddy through dark glass; a lit core of the same colours inside made it glow |
