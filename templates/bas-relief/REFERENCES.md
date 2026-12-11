# REFERENCES.md, Bas-Relief

The reference point this template was built from, in the format of Design Atlas module 00.
If you adopt the template, keep this file next to it: Design Atlas reads it before changing anything.

## Purpose

Persuade. A visitor discovers the paintings and reserves a place for the opening, when the sheets come off.

## Keep

Nothing: this was a new build. If you adapt it, list here what you want kept (layout, palette, faces, the signature).

## Words

bas-relief. Given as an effect: a painting under a white sheet; hovering reveals that part in 3D, like ceramic coming to life.

## Works

- Van Gogh, The Starry Night (1889)
- Hokusai, The Great Wave off Kanagawa (about 1831)
- Turner, The Wreck of a Transport Ship (about 1810)
- Munch, The Scream (1893)
- Dust sheets over paintings during a hang

These works are where the idea started. They were drawn from knowledge of them, not opened in a browser for this build.

## Translation

| Reference | Mechanism on the page |
|---|---|
| bas-relief | Height from the painting's own brightness at two scales, normals from that height, a side light and a varnish highlight: the paint stands up |
| white sheet | A plain cloth surface with soft folds and a faint weave; no pattern on it |
| reveal | A mask painted by the pointer trail; it decays each frame so the sheet settles back over about three seconds |
| coming alive | Inside the reveal each stroke drifts along its own direction, and the painting swells slightly toward the pointer |

## Anchor

An opening night is the moment the sheets come off; the page lets you lift one early.

## Review

- Checked in Chrome at 1440 by 900 and 390 by 844, scrolled and driven with a pointer: no console errors, no sideways scroll.
- Reduced motion: no opening stroke and no drift in the paint; the sheet settles more slowly; the pointer still reveals.
- Replication test: Swap in a collection's own pictures and it is that collection's opening.
- Not this: A white gallery grid of framed thumbnails.
