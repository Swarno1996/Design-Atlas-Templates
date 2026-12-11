"""Writes each template's README.md and REFERENCES.md from one table, so the cards, the catalog and the gallery agree.
Run from the repo root: python3 scripts/cards.py"""
import json, os

T = json.load(open('catalog.json'))

def references(t):
    rows = '\n'.join(f'| {w} | {m} |' for w, m in t['translation'])
    return f"""# REFERENCES.md, {t['name']}

The reference point this template was built from, in the format of Design Atlas module 00.
If you adopt the template, keep this file next to it: Design Atlas reads it before changing anything.

## Purpose

{t['purpose']}

## Keep

Nothing: this was a new build. If you adapt it, list here what you want kept (layout, palette, faces, the signature).

## Words

{', '.join(t['words'])}. {t['words_from']}

## Works

{chr(10).join('- ' + w for w in t['works'])}

These works are where the idea started. They were drawn from knowledge of them, not opened in a browser for this build.

## Translation

| Reference | Mechanism on the page |
|---|---|
{rows}

## Anchor

{t['anchor']}

## Review

- Checked in Chrome at 1440 by 900 and 390 by 844, scrolled and driven with a pointer: no console errors, no sideways scroll.
- Reduced motion: {t['reduced']}
- Replication test: {t['replication']}
- Not this: {t['rut']}
"""

def readme(t):
    return f"""# {t['name']}

**{', '.join(t['words'])}** &times; {t['subject']}

![{t['name']}, desktop](../../assets/shots/{t['slug']}.jpg)

{t['summary']}
{('' if not t.get('effect') else chr(10) + '**The effect.** ' + t['effect'] + chr(10))}{('' if not t.get('study') else chr(10) + '> An early study from 0.1, built before the effect first method. Kept for reference; see the main plates for the current way of working.' + chr(10))}
| | |
|---|---|
| Mode | {t['mode']} |
| Visitor's job | {t['job']} |
| Signature | {t['signature']} |
| Faces | {t['faces']} |
| Palette | {t['palette']} |
| Third party code | {t.get('thirdparty') or 'None. Hand written HTML, CSS and JavaScript' + (', one small WebGL shader' if t.get('webgl') else '') + '; fonts self hosted (OFL).'} |

## The brief that makes it

```text
{t['brief']}
```

## Use it

1. Copy this folder. Open `index.html`; it runs from any static host, no build step.
2. Replace every element marked `data-fill`: prices, hours, addresses and example data are placeholders.
3. Tokens are the CSS custom properties at the top of the file, named after the subject's own materials.
4. Templates that use three.js load it from `../../vendor/three` through an import map; copy that folder too and fix the path.
5. Keep `REFERENCES.md` beside it. With Design Atlas installed, ask Claude to change the template and it starts from this reference point instead of from nothing.

![{t['name']}, phone](../../assets/shots/{t['slug']}-phone.jpg)
"""

for t in T['templates'] + T.get('studies', []):
    d = os.path.join('templates', t['slug'])
    open(os.path.join(d, 'REFERENCES.md'), 'w').write(references(t))
    open(os.path.join(d, 'README.md'), 'w').write(readme(t))
print(len(T['templates']), 'cards written')
