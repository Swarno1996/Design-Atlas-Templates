# Video Glass

**video, glass** &times; a perfumery launching a new scent

![Video Glass, desktop](../../assets/shots/video-glass.jpg)

A product reveal through a rainy shop window: the new scent sits under its spotlight behind misted glass, and the visitor wipes the window to see it.

**The effect.** The whole site is a shop window on a wet evening, and the page itself is behind the glass with the shop. Rain runs down in drops that act as lenses, the pane mists over, and the words and bottles blur away. Your hand wipes the fog and the drops clear and the website shows through; the mist slowly returns. Scrolling walks you along the window from one bottle to the next.

| | |
|---|---|
| Mode | Persuade, product reveal |
| Visitor's job | See the new scent, reserve a bottle |
| Signature | A rain covered, misting window over the whole site, text included, wiped clear by the hand |
| Faces | Bodoni Moda (gold leaf lettering), Jost (text) |
| Palette | Wet night, warm plaster, gold leaf |
| Third party code | three.js 0.187.0, vendored in `vendor/three` and checked (no dependencies, npm audit 0 vulnerabilities); everything else hand written; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page for a perfumery launching a new scent, so that a passer by
  can see it and reserve a bottle.
Effect: video glass. The site is a shop window on a wet evening: a live scene
  behind the glass, rain sliding down it as lenses, mist the hand wipes clear,
  scroll walking along the window from product to product.
Works: rainy shop windows; gold leaf window lettering; bottles on lit plinths.
Not this: a white product page with a big photo.
Must have: hero, the new scent with notes and price, two more scents, the shop.
Floor: text in HTML on the glass; reduced motion stops the rain.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Video Glass, phone](../../assets/shots/video-glass-phone.jpg)
