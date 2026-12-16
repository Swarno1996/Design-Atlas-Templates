# The recipe: how a new website is made from Design Atlas

Every plate in this repo was made the same way. This page is that way, written so you can make the next one. [METHOD.md](METHOD.md) has the way of working, the check every build passes, and how reveal pages for products are built. It follows [Design Atlas](https://github.com/Swarno1996/Design-Atlas) module 00 (reference point) and module 15 (signature).

## The short version

The reference words name **the effect**: how the page looks, moves and answers the visitor. The subject says what the page is **for**. The effect is the core of the page, not an ornament in the hero.

```text
crystal glass spiral   a big crystal in the middle rises and sinks with scroll; the pages turn round it like a carousel
particle scatter       every picture is made of particles; a hand scatters them, scroll flies them into the next picture
bas-relief             a white sheet over a painting; the hand lifts it and the painting rises in relief and moves
video glass            a rainy shop window over a live scene; the hand wipes the mist to look in
pixel space            no gravity; pixels gather into shapes about the page and flip under the hand to show another
```

## 0. Search the ledger

The design ledger of Design Atlas (`scripts/ledger.py search "<the brief in a few words>"` in its folder) gives the closest references with their type, what past builds taught and the rules that apply. Start from its answer, never from nothing. `mix` joins parts that held in different designs into something new. The pages of this repo come as a pack for it: [ledger/](ledger/).

## 1. Write the effect in one line

Before anything else, say what the words do on screen, in three parts:

| Part | Question | Bas-relief |
|---|---|---|
| What you see | What is the page made of? | A plain white sheet with a painting under it |
| What scroll does | What changes as you move down? | Each section puts a different painting under the sheet |
| What the hand does | What answers the pointer or a finger? | The sheet lifts and the painting rises in relief and moves; the sheet settles back |

If you cannot fill all three, the words are a mood, not an effect yet. Ask, or add a word.

## 2. Fill the brief card

```text
Build: a [Persuade | Operate | Read | Experience] page for [subject],
  so that [who] can [the one job].
Keep: [what to keep from an existing design, or "nothing, new build"]
Effect: [the words]. [The one line from step 1.]
Works: [real things to study: a site, an object, a material, a film]
Not this: [the first design anyone would make for this subject]
Must have: [sections, facts and actions the visitor needs]
Floor: [constraints: stack, budget, phones, reduced motion, no unchecked code]
```

| Line | Why it is there |
|---|---|
| Build | The mode sets the rules; the job is the one thing the visitor came to do. |
| Keep | A design you like is refined, never replaced. |
| Effect | The reference point. Without it the model draws the most likely site, which is everyone's. |
| Works | Real things to study, so the effect has detail, physics and material, not a filter. |
| Not this | Names the rut out loud, so the build cannot slide back into it. |
| Must have | What the visitor needs, whatever the effect. |
| Floor | What no effect overrides. |

## 3. Give the subject to the effect, with real pictures

The effect carries the subject's own things: the panes carry the museum's works, the particles form the planetarium's shows, the wall grows the studio's casts, the pixels build the garden's tree, the shop window holds the new scent. Use real pictures (the client's photographs, public domain works, licensed images) or render the product itself; never pictures drawn in code to stand in for art. Swap the subject's pictures in and the same effect becomes a different site.

## 4. Build the effect alone first

The effect is the part most likely to fail. Build it by itself in a real browser: the shader, the physics, the scroll mapping. Get it moving well, then build the page around it.

Things that make it feel real rather than generated:

- **Physics, not tweens.** Springs and damping (panes that sway and settle, particles that return), not fixed animations.
- **Material.** Light, refraction, gloss, grain: the glass bends what is behind it, the glaze has a highlight and crackle.
- **The hand.** The pointer and the finger change it, and it remembers for a moment (the reveal heals, the hole closes).
- **Scroll as travel.** Scrolling moves you through the effect, eased, not a slideshow.

## 5. Build the page, then hold it to the floor

- Text stays in HTML over or beside the effect, readable and selectable.
- Phones get the effect too, lighter: fewer particles, lower pixel ratio, touch instead of hover.
- Reduced motion keeps the page and drops the flight, sway and easing.
- Third party code only after checking it: exact version, no install scripts, `npm audit`, kept in `vendor/`.
- No invented reviews or numbers; example facts are marked `data-fill`.

## 6. Review and record

Look at it moving, at desktop and phone width. Does the effect match the one line? Is it the core of the page? Then write `REFERENCES.md` beside it, so the next change starts from the same point.

## A worked example

Words: **video glass**, with the person's own description: like looking through liquid glass into a video, rain on the glass, the whole site alive, like window shopping. Subject: **a perfumery launching a new scent**.

1. One line: the site is a shop window on a wet evening; a live scene plays behind the glass; rain slides down it as lenses and the glass mists; the hand wipes it clear; scroll walks along the window from product to product.
2. Works: rainy shop windows, gold leaf window lettering, bottles on lit plinths.
3. Subject in the effect: the new scent under its own spotlight, rendered in 3D.
4. Effect alone first: render the shop to a texture, then the glass pass (drops, trails, mist from blurred levels, the wipe mask).
5. Not this: a white product page with a big photo.

The result is [templates/video-glass](templates/video-glass/).
