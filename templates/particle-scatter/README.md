# Particle Scatter

**particle, scatter** &times; a planetarium

![Particle Scatter, desktop](../../assets/shots/particle-scatter.jpg)

A planetarium page where Saturn, the Moon, a spiral galaxy and the dome itself are each made of up to 32,000 particles that scatter from the pointer and re-form as you scroll.

**The effect.** Every picture is made of tens of thousands of particles. Move the cursor or a finger through it and the particles scatter, then spring back into the picture. Scroll to the next section and the whole cloud flies apart and rebuilds as the next picture.

| | |
|---|---|
| Mode | Persuade, place |
| Visitor's job | See tonight's show, book seats |
| Signature | Pictures as particle clouds that scatter under the pointer and morph between sections |
| Faces | Michroma (titles), Red Hat Text (text) |
| Palette | Night, gold, star blue |
| Third party code | three.js 0.187.0, vendored in `vendor/three` and checked (no dependencies, npm audit 0 vulnerabilities); everything else hand written; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page for a planetarium, so that a visitor can see tonight's show
  and book seats.
Effect: particle scatter. Each picture is made of particles; the pointer or a
  finger scatters them and they spring back; scrolling flies the cloud into
  the next picture.
Works: star fields; particle portraits sampled from images.
Not this: a starfield behind a stock planet photo.
Must have: hero, tonight's show, weekend show, tickets and doors.
Floor: fewer particles on phones; reduced motion removes the flight.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Particle Scatter, phone](../../assets/shots/particle-scatter-phone.jpg)
