# Endpaper

**marbling, size bath, comb** &times; a two room bindery making notebooks

![Endpaper, desktop](../../assets/shots/endpaper.jpg)

A bindery where the visitor marbles the endpaper of the notebook they order. Ink drops spread and push the earlier colours aside, a drag draws a stylus through them, a comb makes gel-git or nonpareil. The pattern goes inside the cover in the order form.

> An early study from 0.1, built before the effect first method. Kept for reference; see the main plates for the current way of working.

| | |
|---|---|
| Mode | Persuade, physical product made to order |
| Visitor's job | Order a notebook with its own endpaper |
| Signature | Live mathematical marbling, after Lu, Jaffer and Jin, that becomes the order's endpaper |
| Faces | Libre Caslon Display and Libre Caslon Text |
| Palette | Bookcloth green, Prussian blue, ochre, rose madder, lamp black, gilt |
| Third party code | None. Hand written HTML, CSS and JavaScript; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page for a two room bindery, so that a buyer can order a hand
  bound notebook and choose its endpaper.
Keep: nothing, new build.
Words: marbling, size bath, comb (from the craft itself).
Works: ebru patterns stone, gel-git, nonpareil; Lu, Jaffer and Jin, Mathematical Marbling.
Anchor: the visitor marbles the endpaper of the book they order.
Not this: cream, serif, terracotta artisan default.
Must have: the tray with presets and inks, how marbling works, order form with
  size, pages, cloth, repairs and commissions.
Floor: keyboard can drop ink, the canvas is labelled, reduced motion skips the build.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Endpaper, phone](../../assets/shots/endpaper-phone.jpg)
