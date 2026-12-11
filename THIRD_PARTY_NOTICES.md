# Third party notices

Third party material in this repository: fonts, four public domain paintings, and three.js in `vendor/three`. Everything else (the templates' scripts, shaders and painted pictures) is written for this repo.

## three.js 0.187.0

Copyright 2010-2026 three.js authors, MIT licence (`vendor/three/LICENSE`). From the npm package `three@0.187.0`; checks recorded in `vendor/three/README.md`.

## Paintings

`templates/bas-relief/paintings/` holds four public domain paintings (Van Gogh, Hokusai, Turner, Munch), each painter dead for more than seventy years and each work published before 1929. Sources and checks are in `templates/bas-relief/paintings/CREDITS.md`.

## Fonts

Fonts are self hosted, latin subset only, taken from the `@fontsource` npm packages (official publisher, version 5.x). Before use, each package was checked: font files, CSS and metadata only, no install scripts, no dependencies, no JavaScript. Each is under the SIL Open Font License 1.1, and the licence text sits beside the font files as `<name>-OFL.txt`.

| Font package | Folder | Copyright |
|---|---|---|
| im-fell-english | `assets/fonts` | Google Inc. (as named in the package licence) |
| public-sans | `templates/apiary/fonts` | Copyright 2015 The Public Sans Project Authors (https://github.com/uswds/public-sans) |
| karla | `templates/bas-relief/fonts` | Copyright 2019 The Karla Project Authors (https://github.com/googlefonts/karla) |
| young-serif | `templates/bas-relief/fonts` | Copyright 2023 The Young Serif Project Authors (https://github.com/noirblancrouge/YoungSerif) |
| newsreader | `templates/crystal-glass-spiral/fonts` | Copyright 2020 The Newsreader Project Authors (http://github.com/productiontype/Newsreader) |
| work-sans | `templates/crystal-glass-spiral/fonts` | Copyright 2019 The Work Sans Project Authors (https://github.com/weiweihuanghuang/Work-Sans) |
| libre-caslon-display | `templates/endpaper/fonts` | Copyright 2012 The Libre Caslon Display Authors (https://github.com/impallari/Libre-Caslon-Display) |
| libre-caslon-text | `templates/endpaper/fonts` | Copyright 2012 The Libre Caslon Text Project Authors (https://github.com/impallari/Libre-Caslon-Text) |
| michroma | `templates/particle-scatter/fonts` | Copyright 2011 The Michroma Project Authors (https://github.com/googlefonts/Michroma-font) |
| red-hat-text | `templates/particle-scatter/fonts` | Copyright 2024 The Red Hat Project Authors (https://github.com/RedHatOfficial/RedHatFont) |
| atkinson-hyperlegible | `templates/pixel-desk/fonts` | Copyright 2020 Braille Institute of America, Inc. |
| silkscreen | `templates/pixel-desk/fonts` | Copyright 2001 The Silkscreen Project Authors (https://github.com/googlefonts/silkscreen) |
| atkinson-hyperlegible | `templates/pixel-space/fonts` | Copyright 2020 Braille Institute of America, Inc. |
| silkscreen | `templates/pixel-space/fonts` | Copyright 2001 The Silkscreen Project Authors (https://github.com/googlefonts/silkscreen) |
| archivo | `templates/projection-room/fonts` | Copyright 2020 The Archivo Project Authors (https://github.com/Omnibus-Type/Archivo) |
| big-shoulders-display | `templates/projection-room/fonts` | Google Inc. (as named in the package licence) |
| bodoni-moda | `templates/video-glass/fonts` | Copyright 2020 The Bodoni Moda Project Authors (https://github.com/indestructible-type/Bodoni) |
| jost | `templates/video-glass/fonts` | Copyright 2020 The Jost Project Authors (https://github.com/indestructible-type/Jost) |

Design method: [Design Atlas](https://github.com/Swarno1996/Design-Atlas), Apache 2.0. No files from it are copied here; the templates follow its rules.

The marbling in `templates/endpaper` implements the drop and tine formulas published in S. Lu, A. Jaffer, X. Jin, H. Zhao and X. Mao, "Mathematical Marbling", IEEE Computer Graphics and Applications, 2012. The code is original.
