# REFERENCES.md, Particle Scatter

The reference point this template was built from, in the format of Design Atlas module 00.
If you adopt the template, keep this file next to it: Design Atlas reads it before changing anything.

## Purpose

Persuade. A visitor sees what is showing tonight and at the weekend and books seats.

## Keep

Nothing: this was a new build. If you adapt it, list here what you want kept (layout, palette, faces, the signature).

## Words

particle, scatter. Given as an effect: images made of particles that scatter on touch.

## Works

- Star fields and the planets they show under a dome
- Particle portraits sampled from images

These works are where the idea started. They were drawn from knowledge of them, not opened in a browser for this build.

## Translation

| Reference | Mechanism on the page |
|---|---|
| particle | Each picture is drawn to a canvas, sampled into points with colour, and given depth from brightness |
| scatter | A spring pulls each point home; the pointer pushes points out of a radius, harder the faster it moves |
| section change | New targets for every point and a random kick, so the cloud flies apart and rebuilds |

## Anchor

A planetarium shows things too big or far to touch; here you can put a hand through them.

## Review

- Checked in Chrome at 1440 by 900 and 390 by 844, scrolled and driven with a pointer: no console errors, no sideways scroll.
- Reduced motion: pictures change without the flight and the cloud does not breathe; the pointer still pushes.
- Replication test: The pictures are the planetarium's own shows; any image can be swapped in.
- Not this: A starfield background behind a stock planet photo.
