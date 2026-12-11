# Pixel Space

**pixel, space** &times; an indie game launch

![Pixel Space, desktop](../../assets/shots/pixel-space.jpg)

A game launch page in zero gravity: pixels gather into the title, an astronaut, the price and the launch date, and flip over under the hand to show a second message.

**The effect.** A room without gravity. Hundreds of pixel cubes drift and tumble; on each section they float together into a shape about the page (the game's name, its hero, the price, the date) and bob there weightless. Run the cursor over a shape and its pixels turn over one by one: their other side spells something else.

| | |
|---|---|
| Mode | Persuade, product reveal |
| Visitor's job | Pre-order the game, play the demo |
| Signature | Weightless pixel cubes that form shapes per section and flip to a hidden shape under the hand |
| Faces | Silkscreen (pixel titles), Atkinson Hyperlegible (text) |
| Palette | Air grey, ink, electric blue, coral, sun yellow |
| Third party code | three.js 0.187.0, vendored in `vendor/three` and checked (no dependencies, npm audit 0 vulnerabilities); everything else hand written; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page for an indie game launch, so that a player can pre-order
  it or play the demo.
Effect: pixel space. An anti gravity room: pixels drift and tumble, gather into
  shapes about each section, and turn over under the hand to show another shape.
Works: pixel fonts and sprites; floating objects in a station; flip dot displays.
Not this: a trailer embed with store buttons.
Must have: hero, the game, pre-order with price, launch date and demo.
Floor: text in HTML; fewer pixels on phones; reduced motion skips the drift.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Pixel Space, phone](../../assets/shots/pixel-space-phone.jpg)
