# Projection Room

**video, glass** &times; a one screen neighbourhood cinema

![Projection Room, desktop](../../assets/shots/projection-room.jpg)

A one screen cinema at night. A beam leaves the booth glass and lands on the next showing on the letter board, with dust visible only inside the light. Point at another showing and the beam swings to it. This week runs along an orange film base with sprocket holes.

> An early study from 0.1, built before the effect first method. Kept for reference; see the main plates for the current way of working.

| | |
|---|---|
| Mode | Persuade, place |
| Visitor's job | Pick a showing and buy a ticket |
| Signature | A projector beam from the booth porthole to the showing it lights, on a spring |
| Faces | Big Shoulders Display (letter board), Archivo (text) |
| Palette | Auditorium dark, beam white, colour negative film base orange, felt, seat petrol |
| Third party code | None. Hand written HTML, CSS and JavaScript; fonts self hosted (OFL). |

## The brief that makes it

```text
Build: a Persuade page for a one screen neighbourhood cinema, so that a neighbour
  can pick a showing and buy a ticket.
Keep: nothing, new build.
Words: video, glass. From the subject: booth porthole, beam, film base, letter board.
Works: a projection booth porthole; a foyer letter board; 35 mm edge printing.
Anchor: the beam lands on the next showing and follows the visitor's choice.
Not this: a streaming clone with a poster carousel.
Must have: today's showings, this week by day, ticket prices, the room and access.
Floor: the beam is decoration, the rows are buttons, reduced motion stills everything.
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![Projection Room, phone](../../assets/shots/projection-room-phone.jpg)
