# REFERENCES.md, Cast Hall

The reference point this template was built from, in the format of Design Atlas module 00.
If you adopt the template, keep this file next to it: Design Atlas reads it before changing anything.

## Purpose

Persuade. A visitor learns whether the hall is open now, what is on and how to come to a Thursday drawing evening.

## Keep

Nothing: this was a new build. If you adapt it, list here what you want kept (layout, palette, faces, the signature).

## Words

bas-relief. Given as the reference word; joined by the subject's own: plaster, raking light, museum label.

## Works

- The cast courts of nineteenth century museums: white plaster against dark red walls
- Museum object labels
- Raking light inspection of reliefs

These works are where the idea started. They were drawn from knowledge of them, not opened in a browser for this build.

## Translation

| Reference | Mechanism on the page |
|---|---|
| bas-relief | Letters and an egg and dart moulding drawn as a height map, lit per pixel with ray marched shadows |
| raking light (subject) | A low light whose angle follows the opening hours in the museum's own time zone |
| plaster (subject) | Grain in the shader and a wandering mould seam left on purpose |
| museum label (subject) | The opening status set as an object label with a day ruler |

## Anchor

The visitor's first question is whether the hall is open; the light on the frieze answers it before the label does.

## Review

- Checked in Chrome at 1440 by 900 and 390 by 844: no console errors, no sideways scroll.
- Reduced motion: the light moves without easing and nothing loops; the frieze renders only when the light changes.
- Replication test: The light is tied to this hall's hours, so a copy with other hours shows a different day.
- Not this: A white museum template: hero photograph, serif title, three event cards.
