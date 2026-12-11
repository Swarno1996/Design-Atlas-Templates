# Crystal Glass Spiral

**crystal, glass, spiral** &times; a glass museum's exhibition

![Crystal Glass Spiral, desktop](../../assets/shots/crystal-glass-spiral.jpg)

An exhibition page for a glass museum. The page is the spiral: scroll and it turns, and every work hangs from it as a pane of real refracting glass with the picture inside.

**The effect.** A crystal glass helix runs down the page. Scrolling turns it and lowers your eye; each section is a pane of glass hanging from the spiral on two wires, and the pane for the section you are reading swings round to face you, then sways against the turn and settles.

| | |
|---|---|
| Mode | Persuade, place |
| Visitor's job | See the works, plan a visit |
| Signature | A refracting glass helix that turns with scroll, with panes that hang, swing and settle |
| Faces | Newsreader (titles), Work Sans (text) |
| Palette | Dusk blue, violet, ember orange, frost white |
| Third party code | three.js 0.187.0, vendored in `vendor/three` and checked (no dependencies, npm audit 0 vulnerabilities); everything else hand written; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page for a glass museum's exhibition, so that a visitor can see
  the works in order and book a time.
Effect: crystal glass spiral. A glass helix runs down the page; scroll turns it
  and lowers the eye; each section hangs from it as a glass pane on wires,
  swings round to face you, sways and settles.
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
