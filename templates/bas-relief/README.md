# Bas-Relief

**bas-relief** &times; an exhibition opening

![Bas-Relief, desktop](../../assets/shots/bas-relief.jpg)

An exhibition reveal: four public domain paintings wait under dust sheets until opening night, and the visitor lifts the sheet with their hand.

**The effect.** A plain white sheet lies over the whole page. Under it is a painting. Where the cursor or a finger passes, the sheet lifts and the painting rises through it in relief: thick paint lit from the side, a varnish shine, the brush strokes drifting as if wet. When you move on, the sheet settles back.

| | |
|---|---|
| Mode | Persuade, event and reveal |
| Visitor's job | See the paintings, reserve a place for opening night |
| Signature | A white sheet over a painting that lifts under the pointer, showing the paint in lit relief, moving |
| Faces | Young Serif (titles), Karla (text) |
| Palette | Sheet white, ink, ultramarine; the paintings bring their own colour |
| Third party code | three.js 0.187.0, vendored in `vendor/three` and checked (no dependencies, npm audit 0 vulnerabilities); everything else hand written; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page for an exhibition opening, so that a visitor can discover
  the paintings and reserve a place for opening night.
Effect: bas-relief. A plain white sheet covers the page with a painting under it;
  the pointer lifts the sheet and the painting rises through it as lit relief,
  its strokes moving; the sheet settles back after.
Works: the four paintings; dust sheets over paintings during a hang.
Not this: a white gallery grid of thumbnails.
Must have: hero, one section per painting with its label, opening night details.
Floor: real pictures, plain sheet, text in HTML, touch works, reduced motion stills the paint.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Bas-Relief, phone](../../assets/shots/bas-relief-phone.jpg)
