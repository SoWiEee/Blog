# Vendored pixelcore engine

This is a copy of the pixelcore WebGL2 engine, taken from the local pixelcore skill's `assets/engine` (skill version
0.2.0, declared MIT; the skill names no copyright holder or upstream repository). The home street
(`src/game/street.js`) and the subpage rooms (`src/game/room.js`) import it.

Local changes:

- `gfx/shaders/composite.glsl.js`: `rimLight` and `rimPlane` return black. ANGLE on Direct3D 11, which Windows
  Chrome and Edge use by default, cannot compile them.
- The street and the rooms turn off the `gi` and `sun` light passes (`rendererOptions.nopasses`). On Direct3D 11 their shaders
  take from 3 to more than 13 seconds each to link, which freezes the page.

Do not reformat or edit the rest; refresh it from the skill as one unit and re-apply the patch.
