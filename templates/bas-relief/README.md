# Bas-Relief

**bas-relief** &times; a plaster casting studio

![Bas-Relief, desktop](../../assets/shots/bas-relief.jpg)

A plaster studio's page that is itself a cast wall: sprays of roses, a peony garland and a moth frieze rise out of the plaster as you scroll, and lift toward your hand.

**The effect.** The page is a white plaster wall. As each section arrives, flowers, leaves and moths swell out of the flat wall the way a cast fills its mould: first a faint imprint, then the full relief, lit from the side so every petal throws a soft shadow. Near the hand they lift further into the light and their petals open a little.

| | |
|---|---|
| Mode | Persuade, studio and portfolio |
| Visitor's job | See the studio's work, commission a piece |
| Signature | Real modelled plaster flowers that swell out of a flat wall per section and lift toward the hand |
| Faces | Libre Caslon Text (titles), Karla (text) |
| Palette | Plaster grey white, soft shadow, ink |
| Third party code | three.js 0.187.0, vendored in `vendor/three` and checked (no dependencies, npm audit 0 vulnerabilities); everything else hand written; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page for a plaster casting studio, so that a client can see
  the work and commission a piece.
Effect: bas-relief. The page is a plaster wall; per section, modelled flowers and
  moths swell out of the flat wall like a filling mould and lift toward the hand.
Works: Immersive Garden's plaster wall site; ceiling roses; carved garlands.
Not this: a portfolio grid of photos; a flat image with a brightness height map.
Must have: hero, two works, the studio, contact.
Floor: real geometry, text in HTML, phone placements, reduced motion shows full relief.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Bas-Relief, phone](../../assets/shots/bas-relief-phone.jpg)
