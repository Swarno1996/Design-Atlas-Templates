# three.js 0.187.0 (vendored)

Copied from the npm package `three@0.187.0` (publisher: mrdoob, mugen87; licence MIT, see LICENSE).

Checked before use, 11 December 2026:

- npm integrity `sha512-Qiu7R+Cmh8CstZsY1uJOSWnVlfo7ZtNLV7mF8Jltk3LB3AtDu9cRZlcnRKkAk8Y4z6KKw35z7Y7Urd7jWY8etA==`
- no runtime dependencies; installed with scripts disabled; `npm audit`: 0 vulnerabilities
- the only network calls in the build are three's own file loaders, which these templates do not use

Files: `three.module.js` and `three.core.js` from `build/`, and `RoomEnvironment.js` from `examples/jsm/environments/` with its import path pointed at the local file. Templates load them with an import map, so nothing is fetched from a CDN.

If you copy one template out of this repo, copy this folder with it and fix the path in the template's import map.
