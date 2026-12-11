# The recipe: how a new website is made from Design Atlas

Every plate in this repo was made the same way. This page is that way, written so you can make the next one. It follows [Design Atlas](https://github.com/Swarno1996/Design-Atlas) module 00 (reference point) and module 15 (signature).

## The short version

The reference words name **the effect**: how the page looks, moves and answers the visitor. The subject says what the page is **for**. The effect is the core of the page, not an ornament in the hero.

```text
crystal glass spiral   a glass helix you scroll down; every section hangs from it as a pane that swings to face you
particle scatter       every picture is made of particles; a hand scatters them, scroll flies them into the next picture
bas-relief             the page is one ceramic screen; the pointer raises the hidden picture through the glaze, then it heals
```

## 1. Write the effect in one line

Before anything else, say what the words do on screen, in three parts:

| Part | Question | Crystal glass spiral |
|---|---|---|
| What you see | What is the page made of? | A crystal helix with glass panes hanging on wires |
| What scroll does | What changes as you move down? | The helix turns, the eye descends, the next pane swings round |
| What the hand does | What answers the pointer or a finger? | The panes sway when the spiral turns and settle |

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

## 3. Give the subject to the effect

The effect carries the subject's own things: the panes carry the museum's works, the particles form the planetarium's shows, the glaze hides the studio's pots. Swap the subject's pictures in and the same effect becomes a different site.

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

Words: **crystal glass spiral**. Subject: **a glass museum's exhibition**.

1. One line: a glass helix runs down the page; scroll turns it and lowers the eye; each section hangs from it as a pane on two wires that swings round to face you, sways and settles.
2. Works: glass mobiles hung on wire; leaded, fused, blown and dichroic glass.
3. Subject in the effect: each pane carries one work of the exhibition.
4. Effect alone first: helix, transmission material, scroll to angle mapping, spring per pane.
5. Not this: a carousel of artwork photos.

The result is [templates/crystal-glass-spiral](templates/crystal-glass-spiral/).
