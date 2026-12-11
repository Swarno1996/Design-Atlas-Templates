# The recipe: how a new website is made from Design Atlas

Every template in this repo was made the same way. This page is that way, written so you can make the next one. It follows [Design Atlas](https://github.com/Swarno1996/Design-Atlas) module 00 (reference point) and module 15 (signature); read those for the full rules.

## The short version

A website is the meeting of two things: **what the subject does** and **a word that is not about the subject**. The signature lives where they touch.

```text
subject's verb  x  word's mechanism  =  signature
book a service     spiral that breathes   the hairspring you are paying to have regulated
know if it's open  raking light           light on the frieze that follows the opening hours
book a desk        pixel                  a pixel floor plan where each desk is a button
```

A word on its own makes a theme. A subject on its own makes the average site of its category. The cross makes something another site could not copy.

## 1. Write the brief card

Copy this, fill every line, give it to Claude with Design Atlas installed.

```text
Build: a [Persuade | Operate | Read | Experience] [page | tool | site] for [subject, in one line],
  so that [who] can [the one job].
Keep: [what to keep from an existing design, or "nothing, new build"]
Words: [three to five reference words]. From the subject: [two or three of its own materials].
Works: [two to four real things to study: a site, a printed object, a tool, a film, a place]
Anchor: [where one word meets what the subject does]
Not this: [the first design anyone would make for this subject]
Must have: [sections, facts and states the visitor needs]
Floor: [constraints: stack, budget, accessibility, no third party code]
```

Each line has a reason:

| Line | Why it is there |
|---|---|
| Build | The mode sets the rules (a tool is calm and dense; a landing page persuades). The job is the one thing the visitor came to do. |
| Keep | A design you like is refined, never replaced. |
| Words | The reference point. Without it the model draws the most likely site, which is everyone's. |
| From the subject | Words from the subject's own world (its tools, materials, paperwork) keep the design true. |
| Works | Real things to study, so the words become mechanisms instead of decoration. |
| Anchor | Ties the effect to the meaning, so it is a signature and not a costume. |
| Not this | Names the rut out loud, so the build cannot slide back into it. |
| Must have | What the visitor needs, regardless of style. |
| Floor | What no style overrides. |

## 2. Translate the words into mechanisms

A word becomes a table: what it is, and what it does on the page. Write the table before any code.

| Word | Paint (avoid) | Mechanism (use) |
|---|---|---|
| bas-relief | a stone texture behind text | letters as a height map, lit by a light whose angle means something |
| glass | a frosted card | refraction of something with detail beneath it |
| pixel | a pixel font on a normal page | the thing the visitor uses is drawn in pixels and still works |
| marbling | a marble photo background | ink that spreads and combs by the real maths, and becomes the product |

More words and their mechanisms are in [LEXICON.md](LEXICON.md).

## 3. Find the anchor

List the subject's verbs (book, visit, choose, check, order, learn). List what each word can do (breathe, reveal, carve, glow, spread, point). Find the pair where the word's action *is* the subject's verb. That pair is the signature. One per site; everything else stays conventional, so it is easy to use.

## 4. Build the risky part alone first

The signature is the part most likely to fail: a shader, a simulation, a drawing. Build it alone, look at it in a real browser, fix it, then build the page around it.

## 5. Build the page, then hold it to the floor

- Headline, one sentence and the main action visible at 1280 by 800.
- Every effect has a still fallback and respects reduced motion; anything that moves longer than five seconds can be paused.
- Real buttons and form controls under any drawing; keyboard paths; 44 pixel targets.
- No invented reviews, logos or numbers. Placeholder facts are marked `data-fill` so they can be found and replaced.
- No third party code you have not checked. These templates use none.

## 6. Review against the words and the purpose

Look at it at desktop and phone widths. Ask: does the word show as a mechanism, not paint? Does the signature serve the job? Would the replication test pass: could a competitor in the same category use this page by changing the logo? If yes, the anchor is not tied to the subject yet.

## 7. Record it

Write `REFERENCES.md` next to the site (every template here has one). The next change starts from it instead of from nothing.

## A worked example

The words **crystal, glass, spiral** with a **watch repair bench**:

1. Subject verbs: book a service, get a quote, know it is in good hands.
2. Word mechanisms: crystal refracts; glass magnifies what is under it; a spiral coils and uncoils.
3. Cross: the spiral a watchmaker regulates is the hairspring; it coils and uncoils with every beat; the crystal over it is the watch's own glass.
4. Signature: the balance and hairspring breathing under a domed, refracting crystal. The printout section shows the measure a service improves.
5. Not this: dark luxury, brass on near black, a product photo on a gradient.

The result is [templates/hairspring](templates/hairspring/).
