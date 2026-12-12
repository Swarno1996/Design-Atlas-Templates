# Pixel Space

**pixel, space** &times; a night garden of old cherry trees

![Pixel Space, desktop](../../assets/shots/pixel-space.jpg)

A garden's page for its flowering nights: a cherry tree made of pixels that scatters under the hand and reforms, section by section, into cherries, a blossom and tree rings.

**The effect.** An old cherry tree stands on a mossy stone in a misty wood at night, and every part of it is a pixel: thousands of square points making bark, blossom and stone, lit by the moon. Touch it and the pixels under your hand blow away like petals, float a while without weight, glowing, then drift home. Drag to turn the tree. Scroll and the pixels lift off and gather into the next shape: a pair of cherries, a single blossom, the rings of a cut trunk.

| | |
|---|---|
| Mode | Persuade, place and membership |
| Visitor's job | Learn about the garden, adopt a tree, visit when it opens |
| Signature | A 3D tree built from pixels that blow away under the hand like petals and gather again into each section's shape |
| Faces | Newsreader (titles and text), IBM Plex Mono (labels) |
| Palette | Night blue, mist grey, blossom pink, bark brown, cherry red |
| Third party code | three.js 0.187.0, vendored in `vendor/three` and checked (no dependencies, npm audit 0 vulnerabilities); everything else hand written; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page for a night garden of old cherries, so that a visitor can
  learn about it, adopt a tree and come when it flowers.
Effect: pixel space. A 3D cherry tree made of pixels in a misty wood; the hand
  scatters them like petals into weightless dust that drifts home; scroll gathers
  them into cherries, a blossom and tree rings.
Works: mengto's Saltmere tree; yozakura; tree rings.
Not this: a photo slider; pixel text cubes.
Must have: hero with the tree, the trees, the flower, adopt, visit.
Floor: text in HTML, fewer pixels on phones, touch scatters, reduced motion snaps shapes.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Pixel Space, phone](../../assets/shots/pixel-space-phone.jpg)
