// @ts-check
// What the street and the rooms share: a plan turned into picture, palette, collision and light, the ground stage
// painted from the collision grid, and the hero (the same figure in every scene).
import {
  blockoutScene,
  buildPalette,
  createHero,
  createTilemap,
  formPlane,
  formRelief,
  hexToLinear,
  paintSurface,
  patternOf,
  planGrid,
  rampFrom,
  registerPalette,
  setFrame,
  shapeFn,
  shapeMask,
  withUrlEnv,
  Z,
} from "./engine/pixelcore.js";

// the hero: dark legs, a light coat, the site's blue as the scarf
const SKIN = rampFrom([0x2c1810, 0x6e4030, 0xb07858, 0xdcaa84, 0xf6dcc0], 6);
const TOP = rampFrom([0x2e3442, 0x5a6476, 0x9aa4b4, 0xd8dee8], 6);
const LEGS = rampFrom([0x0e1016, 0x232832, 0x3c4452], 5);
const ACCENT = rampFrom([0x1a2a5a, 0x386ea9, 0x91b2f0], 5);
const HAIR = rampFrom([0x140e0c, 0x3a2418, 0x6a4430], 5);
export const HERO_H = 26;
export const END = Math.ceil(HERO_H / 2);

/** @param {any} s */
const isSlab = (s) => s.plane === "play" && s.material?.cast === "slab";

/**
 * A plan at view W x H: the blockout without the slabs (ART), the collision grid, the env and the lamps.
 * @param {any} basePlan @param {number} W @param {number} H @param {string} name palette name
 * @param {{ tiles?: string }} [o] the ground's pattern
 */
export function sceneFromPlan(basePlan, W, H, name, o = {}) {
  const plan = { ...basePlan, size: [W, H] };
  const S = setFrame(W, H);
  const px = S.px;
  const B = blockoutScene(plan, { view: [W, H], figures: false });
  const ART = blockoutScene(
    {
      ...plan,
      shapes: plan.shapes.filter((/** @type {any} */ s) => !isSlab(s)),
    },
    { view: [W, H], figures: false },
  );
  const GRID = planGrid(plan, [W, H], { slopes: true });
  const slab = plan.shapes.find(isSlab);
  const RAMP = plan.palette.ramps[slab.material.ramp];
  const BODY = Math.min(
    RAMP.length - 2,
    Math.max(1, slab.material.body ?? RAMP.length >> 1),
  );
  registerPalette(
    name,
    buildPalette({ colors: B.colors, ramps: [SKIN, TOP, LEGS, ACCENT, HAIR] }),
  );
  const ENV = withUrlEnv(
    B.stack.apply({
      ...B.env,
      palette: name,
      areas: [],
      bloom: { halo: 0 },
      // hard-stepped pools: flat levels read as pixel art, a smooth falloff blotches through the palette
      lights: { dither: 0, wobble: 0.12, levels: -1 },
    }),
  );
  const LIGHTS = B.lamps.map(
    (/** @type {any} */ l, /** @type {number} */ i) => ({
      name: `lamp${i + 1}`,
      ...l,
      color: hexToLinear(l.color),
      kind: "point",
      intensity: 1,
    }),
  );
  /** the ground, painted from the grid's own tiles @type {any} */
  const ground = {
    name: "ground",
    paint(/** @type {any} */ ctx) {
      const P = ctx.layers.surface;
      const s = ctx.surface;
      const body = shapeMask(s.solid, s.w, s.h);
      const crust = shapeFn(
        0,
        0,
        s.w,
        s.h,
        (/** @type {number} */ x, /** @type {number} */ y) =>
          s.solid[y * s.w + x] && s.up[y * s.w + x] <= 2 ? 1 : 0,
      );
      paintSurface(
        P,
        body,
        formRelief({
          surface: s,
          round: px(6),
          bumps: [[0.02 / S.k, S.len(9)]],
          seed: ctx.seed,
        }),
        {
          ramp: RAMP,
          body: BODY,
          pattern: patternOf(o.tiles ?? "tiles", {
            cell: [px(16), px(6)],
            seed: ctx.seed + 1,
          }),
          wear: 0.3,
          occ: 255,
          seed: ctx.seed + 1,
        },
        { z: Z.SURFACE },
      );
      paintSurface(
        P,
        crust,
        formPlane({ pitch: 60 }),
        { ramp: RAMP, body: BODY + 1, occ: 255 },
        {
          z: Z.SURFACE,
          ztest: false,
        },
      );
    },
  };
  return { plan, S, B, ART, GRID, ENV, LIGHTS, ground };
}

/** The tilemap with walls inset for the hero, and the hero drawn on it. @param {any} GRID @param {number} H */
export function heroOn(GRID, H) {
  const MAP = createTilemap(GRID, { inset: END });
  const HERO = createHero({
    H: HERO_H,
    skin: SKIN,
    top: TOP,
    legs: LEGS,
    hair: HAIR,
    brow: LEGS[0],
    outline: 0x0a0c11,
    head: 0.32,
    z: Z.HERO,
    name: "hero",
    face: true,
    cloth: { joint: "neck", ramp: ACCENT, n: 6 },
    ground: (/** @type {number} */ x, /** @type {number} */ y) =>
      MAP.groundBelow(x, y - 2, H),
  });
  return { MAP, HERO };
}
