# Bas-Relief

**bas-relief, ceramic** &times; a porcelain studio

![Bas-Relief, desktop](../../assets/shots/bas-relief.jpg)

A porcelain studio's page drawn as one ceramic surface. The pointer presses a trail into a mask; inside it the hidden picture becomes a height map and rises as lit relief, and the mask heals over two seconds.

**The effect.** The whole page is one glazed porcelain screen. Pictures sleep under the glaze: move the cursor across it and the picture beneath rises through the glaze in 3D relief, glossy and lit, then the glaze closes over it again when you move on.

| | |
|---|---|
| Mode | Persuade, maker |
| Visitor's job | See the work, book a class |
| Signature | A porcelain screen where the pointer raises the hidden picture as glossy relief, then it heals |
| Faces | Young Serif (titles), Karla (text) |
| Palette | Porcelain white, cobalt, crackle grey |
| Third party code | three.js 0.187.0, vendored in `vendor/three` and checked (no dependencies, npm audit 0 vulnerabilities); everything else hand written; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page for a porcelain studio, so that a visitor can see the work
  and book a class.
Effect: bas-relief. The whole page is a glazed ceramic screen; hovering raises
  the hidden picture through the glaze as lit 3D relief, which sinks back
  when the pointer moves on.
Works: celadon and copper red glazes; low relief tiles; crackle glaze.
Not this: a white minimal shop grid.
Must have: hero, vessels, relief tiles, classes.
Floor: text in HTML over the glaze; a first stroke shows the effect; touch works.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Bas-Relief, phone](../../assets/shots/bas-relief-phone.jpg)
