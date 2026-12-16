# Changelog

## 0.6.0, 16 December 2026

- The design ledger moved into the Design Atlas skill (0.8.0), where Claude can use it without this repo. Its references and rules are the starter pack there.
- `ledger/` now holds this repo's own knowledge as a pack: the five pages with their type, motion, colour and verdicts, ready to import into anyone's ledger.
- METHOD, RECIPE and README point to the ledger in the skill. Wording in two REFERENCES files cleaned.

## 0.5.1, 15 December 2026

- Ledger: two new rules. Quiet the picture behind the words instead of covering it, and let the person choose the typeface on the real page.

## 0.5.0, 15 December 2026

- New: the design ledger (`ledger/`). Seventeen references with the typeface, size, weight, spacing, buttons and place of the words (eight measured in the browser, one with only its typeface measured, eight judged by eye, each marked), builds with their verdicts, and twelve rules drawn from both. `ledger.py` searches it with a brief and checks a type plan before building; `measure.js` reads the type of any site from the console.
- METHOD and RECIPE start from the ledger. The check before showing has two new questions: does the type hold, and could each effect happen in that place. Three new fixes: quieting a picture behind words, holding a horizon on every screen shape, and timing on the visitor's kind of graphics card.

## 0.4.1, 12 December 2026

- The repo now holds only what you need to use it: the four early pages from 0.1 (Pixel Desk, Projection Room, Endpaper, Apiary) and the development notes are removed. METHOD.md keeps the way of working, the check every build passes before it is shown, and the fixes that check has found.

## 0.4.0, 12 December 2026

- LEARNINGS.md: why builds kept failing (built from words instead of references, faked modelled form, judged by "it runs", never compared), what the liked plates share, and the gate every build now passes: a reference, one line, the signature built alone, a side by side with the reference and the best plate, then the whole page.
- Bas-Relief rebuilt from a reference (a plaster wall site): the page is a plaster wall, and modelled roses, a peony garland and moths swell out of it like a filling mould as each section arrives, lifting toward the hand. The paintings and the sheet are gone.
- Pixel Space rebuilt from a reference (a pixel tree site): a 3D cherry tree of 30,000 pixels on a mossy stone in a misty wood; touch blows the pixels away like petals into weightless dust that drifts home, drag turns the tree, and scroll gathers them into cherries, a blossom and tree rings. The game page and its pixel text are gone.
- Video Glass: the page's own words now sit behind the glass with the shop, so the drops bend them and the mist hides them until the hand wipes it clear; the HTML stays for links, focus and screen readers. Touch and keyboard focus wipe too.
- Crystal Glass Spiral: the crystal is zoned in colour (violet, blue, sea green, honey, rose) with a lit core that its faces split and bend; everything else kept.

## 0.3.0, 11 December 2026

- Bas-Relief rebuilt from the feedback: a plain white sheet over real paintings (Van Gogh, Hokusai, Turner, Munch, all public domain, credited); the hand lifts the sheet and the painting rises in lit relief with its strokes moving. The tiled crackle and the pictures drawn in code are gone.
- Crystal Glass Spiral restructured, look kept: one big twisted crystal with dispersion in the middle rises and sinks with scroll, and the pages turn round it on a glass ring like a carousel.
- New: Video Glass (a rainy, misted shop window over a live 3D shop, wiped clear by the hand) and Pixel Space (weightless pixels that form shapes per section and flip under the hand).
- METHOD.md records how good pages are made here, what went wrong in 0.1 and 0.2, and how to build product reveal pages. RECIPE and LEXICON updated; moving clips of every plate in the README and the gallery.

## 0.2.0, 11 December 2026

- The reference words now name the effect, and the effect is the core of the page. Three new plates built as real animation: Crystal Glass Spiral (a refracting glass helix with hanging panes that swing to face you as you scroll), Particle Scatter (pictures of up to 32,000 particles that scatter under the hand and morph between sections), Bas-Relief (a porcelain screen where the pointer raises the hidden picture as lit relief that heals).
- Removed Hairspring and Cast Hall, which these replace. Pixel Desk, Projection Room, Endpaper and Apiary are kept as earlier studies.
- three.js 0.187.0 vendored in `vendor/three` after a check (exact version, no dependencies, npm audit clean).
- RECIPE.md rewritten around writing the effect in one line (what you see, what scroll does, what the hand does); the brief card has an Effect line. LEXICON.md opens with the built effects.

## 0.1.0, 11 December 2026

- Six templates, each from a subject and reference words, built by hand with no third party code: Hairspring (crystal, glass, spiral), Cast Hall (bas-relief), Pixel Desk (pixel, space), Projection Room (video, glass), Endpaper (marbling), Apiary (wax frame, an Operate tool).
- RECIPE.md with the brief card and the method, LEXICON.md with thirty words and their mechanisms, IDEAS.md with twenty unbuilt combinations.
- Gallery page, screenshots, and a REFERENCES.md per template in the Design Atlas format.
