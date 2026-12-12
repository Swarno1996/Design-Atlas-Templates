# Crystal Glass Spiral

**crystal, glass, spiral** &times; a glass museum's exhibition

![Crystal Glass Spiral, desktop](../../assets/shots/crystal-glass-spiral.jpg)

An exhibition page for a glass museum. A faceted crystal twice your height turns in the middle of the page, and the works hang round it on a glass ring like a carousel.

**The effect.** One big twisted crystal, zoned in colour from a violet foot through blue, sea green and honey to a rose tip, stands in the middle of the page, bending and splitting the light behind it. It rises and sinks as you scroll. Round it, on a glass ring, hang the pages as panes of glass: each scroll turns the carousel and brings the next pane to the front, where it swings, faces you and settles.

| | |
|---|---|
| Mode | Persuade, place |
| Visitor's job | See the works, plan a visit |
| Signature | A central crystal that rises and sinks with scroll, with the pages turning round it as glass panes |
| Faces | Newsreader (titles), Work Sans (text) |
| Palette | Dusk blue, violet, ember orange, frost white, and the crystal's zones: violet, blue, sea green, honey, rose |
| Third party code | three.js 0.187.0, vendored in `vendor/three` and checked (no dependencies, npm audit 0 vulnerabilities); everything else hand written; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page for a glass museum's exhibition, so that a visitor can see
  the works and book a time.
Effect: crystal glass spiral. One big twisted crystal in the middle of the page
  rises and sinks with scroll; the pages hang round it on a glass ring like a
  carousel, and each scroll brings the next pane to the front.
Works: glass mobiles on wire; leaded, fused, blown and dichroic glass.
Not this: an artwork carousel with fades.
Must have: hero, four works with text, visit details.
Floor: text stays in HTML beside the 3D; reduced motion removes sway and easing.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Crystal Glass Spiral, phone](../../assets/shots/crystal-glass-spiral-phone.jpg)
