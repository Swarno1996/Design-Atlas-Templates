# Pixel Desk

**pixel, space** &times; a coworking floor in an old print works

![Pixel Desk, desktop](../../assets/shots/pixel-desk.jpg)

A coworking space where the floor plan, drawn in pixels, is the booking form. Free desks glow, taken desks have someone at them, daylight from the north windows leans with the hour. Pick a day, click a desk, book it.

> An early study from 0.1, built before the effect first method. Kept for reference; see the main plates for the current way of working.

| | |
|---|---|
| Mode | Persuade with a working tool, place |
| Visitor's job | Book a desk for a day |
| Signature | A pixel floor plan of 32 desks where each desk is a real button |
| Faces | Silkscreen (pixel labels and headings), Atkinson Hyperlegible (text) |
| Palette | Linoleum green, birch plywood, cork, concrete, a lamp yellow for free desks |
| Third party code | None. Hand written HTML, CSS and JavaScript; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page with a working tool for a coworking floor in an old print
  works, so that a freelancer can book a desk for a day.
Keep: nothing, new build.
Words: pixel, space. From the subject: floor plan, desk, daylight.
Works: top down tile interiors of early handheld games; architectural floor plans.
Anchor: the pixel floor plan is the booking form.
Not this: stock laptop photos and a three tier pricing table.
Must have: day picker, desk buttons with keyboard and list alternatives,
  what a day includes, prices, where to find it.
Floor: real buttons over the canvas, arrow keys between desks, 44px targets in the list.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Pixel Desk, phone](../../assets/shots/pixel-desk-phone.jpg)
