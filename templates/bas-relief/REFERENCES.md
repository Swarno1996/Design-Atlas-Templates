# REFERENCES.md, Bas-Relief

The reference point this template was built from, in the format of Design Atlas module 00.
If you adopt the template, keep this file next to it: Design Atlas reads it before changing anything.

## Purpose

Persuade. A visitor sees the vessels and relief tiles and books a class.

## Keep

Nothing: this was a new build. If you adapt it, list here what you want kept (layout, palette, faces, the signature).

## Words

bas-relief, ceramic. Given as an effect: a complete ceramic screen where hovering reveals a 3D image that sinks back.

## Works

- Celadon, tenmoku and copper red glazes
- Low relief tiles
- Crackle in old porcelain glaze

These works are where the idea started. They were drawn from knowledge of them, not opened in a browser for this build.

## Translation

| Reference | Mechanism on the page |
|---|---|
| ceramic | A shader glaze: porcelain white, fine crackle, soft undulation, a sharp glaze highlight |
| bas-relief | Height from the hidden picture's brightness, normals from that height, lit from the upper left |
| reveal | A mask render target painted by the pointer trail, decaying each frame so the glaze closes again |
| lip | A ridge where the mask is half open, like glaze breaking over an edge |

## Anchor

A potter's work is under the glaze; the page makes you find it with your hand.

## Review

- Checked in Chrome at 1440 by 900 and 390 by 844: no console errors, no sideways scroll.
- Reduced motion: no opening stroke, the glaze heals more slowly; the pointer still reveals.
- Replication test: Each section's hidden picture is the studio's own work; swap in photographs.
- Not this: A white minimal shop grid of product photos.
