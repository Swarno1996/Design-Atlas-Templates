# Cast Hall

**bas-relief** &times; a small museum of plaster casts

![Cast Hall, desktop](../../assets/shots/cast-hall.jpg)

A museum of plaster casts whose name is carved in a relief frieze and lit by raking light. The light is the day: low from the east when the doors open, low from the west when they close, cold and dim when the hall is shut. A pointer can hold a lamp to it, the way a conservator reads a relief.

| | |
|---|---|
| Mode | Persuade, place |
| Visitor's job | Know if it is open now, plan a visit, book a drawing evening |
| Signature | A height map frieze with cast shadows, its light angle set by the museum's opening hours |
| Faces | Marcellus (inscriptional capitals), Libre Franklin (labels and text) |
| Palette | Gallery red walls, plaster white, charcoal paper, slate |
| Third party code | None. Hand written HTML, CSS and JavaScript, one small WebGL shader; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page for a small museum of plaster casts, so that a visitor
  can tell if it is open, see what is on and book a drawing evening.
Keep: nothing, new build.
Words: bas-relief. From the subject: plaster, raking light, museum label.
Works: nineteenth century cast courts; museum object labels; raking light inspection.
Anchor: the light on the carved name follows the opening hours.
Not this: white museum template, hero photo, three event cards.
Must have: open now status, what is on, Thursday drawing evenings, hours, access.
Floor: no third party code, render on demand, a still fallback without WebGL.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Cast Hall, phone](../../assets/shots/cast-hall-phone.jpg)
