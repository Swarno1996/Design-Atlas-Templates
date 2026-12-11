# Apiary

**wax frame, hive scale, linden flow** &times; a twelve hive beekeeping cooperative

![Apiary, desktop](../../assets/shots/apiary.jpg)

A working tool for a beekeeping cooperative. The hives that need a look today come first, with the reason in beekeeping terms. Each hive is drawn as ten frames filled to the stores its scale reports, so the grid reads like opening the boxes. The chart marks the linden flow and the drop that means a swarm.

> An early study from 0.1, built before the effect first method. Kept for reference; see the main plates for the current way of working.

| | |
|---|---|
| Mode | Operate |
| Visitor's job | See which hive needs a visit today, and why |
| Signature | Hives drawn as frames of comb filled from each hive's own weight |
| Faces | Public Sans, one family, tabular figures |
| Palette | Wax, comb gold, honey for actions, hive paints blue, yellow, white and green, propolis brown for warnings |
| Third party code | None. Hand written HTML, CSS and JavaScript; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: an Operate tool for a twelve hive beekeeping cooperative, so that a
  beekeeper can see which hive needs a visit today, and why.
Keep: nothing, new build.
Words: wax frame, hive scale, linden flow (from the work itself).
Works: hive scale graphs; paper hive record cards; a ten frame box from above.
Anchor: hives drawn as frames filled from their own weight.
Not this: four KPI tiles, a line chart and a donut.
Must have: needs a look list, weight and brood temperature chart with table view,
  all hives, inspection log, empty state for no sites.
Floor: status by icon and words as well as colour, tabular figures, one family.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Apiary, phone](../../assets/shots/apiary-phone.jpg)
