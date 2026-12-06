// @ts-check
// The home page street: a night street of five shopfronts and a notice board, built on the vendored pixelcore engine.
// The plan (street.plan.json) comes from art/home-street/make_brief.py; DOORS here must match its door centres.
//
// mountStreet() bakes the scene, starts the hero at the notice board and reports what the page needs:
//   onNear(id | null)   the spot the hero stands at changed (a door id, 'board', or null)
//   onEnter(id)         the door-opening animation finished: the page navigates
//   onBoard()           the hero reached the notice board after a click on it (or pressed up at it)
import basePlan from "./street.plan.json" with { type: "json" };
import {
  bakeScene,
  createApp,
  createCamera,
  createLamp,
  createLife,
  createMoverWorld,
  createPilot,
  createPlatformer,
  createVirtualInput,
  createWind,
  font,
  STEP,
  stampText,
} from "./engine/pixelcore.js";
import { END, HERO_H, heroOn, sceneFromPlan } from "./kit.js";

/** Door centres in world px (the plan's world is 720 x 180). */
export const DOORS = [
  { id: "about", x: 150, label: "ABOUT" },
  { id: "portfolio", x: 270, label: "PORTFOLIO" },
  { id: "blog", x: 390, label: "BLOG" },
  { id: "archive", x: 510, label: "ARCHIVE" },
  { id: "search", x: 630, label: "SEARCH" },
];
export const BOARD = { id: "board", x: 60 };
const GROUND = 160;
const NEAR = 12; // px from a spot's centre that counts as standing at it
const VIEW_H = 180;

/** The view width for a canvas aspect: whole frame height, width between a phone column and a wide desktop. */
export function viewWidth(/** @type {number} */ aspect) {
  return Math.max(160, Math.min(400, Math.round((VIEW_H * aspect) / 2) * 2));
}

/**
 * @param {{ canvas: HTMLCanvasElement | null, width?: number,
 *   onNear?: (id: string | null) => void, onEnter?: (id: string) => void, onBoard?: () => void }} opts
 */
export async function mountStreet(opts) {
  const W = opts.width ?? 320;
  const H = VIEW_H;
  const { plan, B, ART, GRID, ENV, LIGHTS, ground, S } = sceneFromPlan(
    basePlan,
    W,
    H,
    "street",
  );
  const WW = plan.scene[0];

  /** the shop names, lettered dark on each lit sign @type {any} */
  const signs = {
    name: "signs",
    paint(/** @type {any} */ ctx) {
      for (const d of DOORS) {
        stampText(ctx.layers.surface, d.label, d.x, GROUND - 40, {
          font: font.FONT_UI,
          color: 0x1a2240,
          align: "center",
        });
      }
    },
  };

  const { MAP, HERO } = heroOn(GRID, H);
  const IDLE = createVirtualInput(["left", "right", "up", "down", "jump"]);
  const SPOTS = [BOARD, ...DOORS];

  /** what a click at world px (x, y) points at: a spot (its shop front or the board) or a bare x */
  const spotAt = (/** @type {number} */ x, /** @type {number} */ y) => {
    if (x >= 34 && x <= 86 && y >= 104 && y <= GROUND) return BOARD;
    return DOORS.find((d) => Math.abs(x - d.x) <= 48 && y <= GROUND) ?? null;
  };

  /** @param {any} app */
  function createSim(app) {
    const cam = createCamera({ viewW: W, viewH: H, seed: app.seed });
    const startX = Math.round(basePlan.start[0] * WW);
    const sim = {
      cam,
      world: /** @type {any} */ (null),
      ctl: /** @type {any} */ (null),
      life: /** @type {any} */ (null),
      wind: /** @type {any} */ (null),
      /** auto-walk: the pilot, and what to do on arrival */
      pilot: /** @type {any} */ (null),
      goal: /** @type {{ id: string, x: number } | null} */ (null),
      /** door opening: ticks since it began, and which door */
      entering: /** @type {{ id: string, x: number, t: number } | null} */ (
        null
      ),
      near: /** @type {string | null} */ (null),
      reset() {
        sim.world = createMoverWorld(MAP);
        sim.ctl = createPlatformer(sim.world, startX - 4, GROUND - 16, {});
        sim.pilot = null;
        sim.goal = null;
        sim.entering = null;
        HERO.reset(sim.ctl.anim.x, sim.ctl.anim.y, 1);
        sim.wind = createWind({
          x: S.len(10),
          gust: S.len(16),
          seed: app.seed,
        });
        ENV.areas.length = 0;
        sim.life = createLife({
          wind: sim.wind,
          events: app.events,
          view: [W, H],
          seed: app.seed,
          layers: B.stack,
        });
        for (const [i, l] of B.lamps.entries()) {
          const { name, color, intensity } = LIGHTS[i];
          sim.life.add(
            createLamp({
              x: l.x,
              y: l.y,
              color,
              intensity,
              radius: l.radius,
              model: "steady",
              important: i === 0,
              name,
            }),
          );
        }
        cam.setScene({ pxW: GRID.pxW, pxH: GRID.pxH });
        cam.snap(sim.ctl.body);
      },
      /** walk to a spot (or a bare x) and act on arrival @param {{ id: string, x: number } | number} to */
      walkTo(to) {
        if (sim.entering) return;
        const x = typeof to === "number" ? to : to.x;
        sim.goal = typeof to === "number" ? null : to;
        sim.pilot = createPilot(sim.ctl, [
          { to: Math.max(END + 4, Math.min(WW - END - 4, x)), tol: 2 },
        ]);
      },
      /** act on the spot the hero stands at */
      activate() {
        const spot = SPOTS.find((s) => s.id === sim.near);
        if (!spot || sim.entering) return;
        if (spot === BOARD) opts.onBoard?.();
        else sim.entering = { id: spot.id, x: spot.x, t: 0 };
      },
      /** @param {number} dt @param {any} input */
      step(dt, input) {
        const { world, ctl, life } = sim;
        const keys = ["left", "right", "jump"].some((a) => input.down?.(a));
        if (keys && sim.pilot) {
          sim.pilot = null;
          sim.goal = null;
        }
        const p = input.pointer;
        if (p?.pressed && !sim.entering && p.x >= 0) {
          const wx = cam.x + p.x;
          const wy = cam.y + p.y;
          sim.walkTo(spotAt(wx, wy) ?? Math.round(wx));
        }
        world.update(dt);
        if (sim.entering) {
          sim.entering.t++;
          ctl.update(dt, IDLE);
          if (sim.entering.t === 40) opts.onEnter?.(sim.entering.id);
        } else if (sim.pilot) {
          sim.pilot.update(dt);
          ctl.update(dt, sim.pilot.input);
          if (sim.pilot.done) {
            const goal = sim.goal;
            sim.pilot = null;
            sim.goal = null;
            if (goal) {
              sim.near = goal.id;
              sim.activate();
            }
          }
        } else {
          ctl.update(dt, input);
          if (input.pressed?.("up")) sim.activate();
        }
        const at =
          SPOTS.find((s) => Math.abs(ctl.anim.x - s.x) <= NEAR)?.id ?? null;
        if (at !== sim.near) {
          sim.near = at;
          opts.onNear?.(at);
        }
        HERO.update(dt, ctl.anim, sim.wind.sample);
        life.actor(ctl.body, ctl.anim.vx, ctl.anim.vy);
        life.update(dt, cam);
        cam.update(dt, ctl.body);
      },
    };
    sim.reset();
    return sim;
  }

  /** @type {ReturnType<typeof createSim> | null} */
  let current = null;

  /** @param {any} app */
  function street(app) {
    const baked = bakeScene({
      grid: GRID,
      layers: B.stack.layers,
      stages: [ground, ...ART.stages, signs],
      view: [W, H],
      size: B.size,
      seed: B.seed,
    });
    const sim = createSim(app);
    current = sim;
    return {
      camera: sim.cam,
      enter() {
        app.renderer.setEnvironment(ENV);
        app.renderer.preloadPalette("street");
        app.setLayers(baked);
      },
      update(/** @type {number} */ dt) {
        sim.step(dt, app.input);
      },
      time(/** @type {number} */ t) {
        sim.reset();
        for (let i = 0, n = Math.round(t / STEP); i < n; i++)
          sim.step(STEP, IDLE);
      },
      render(/** @type {any} */ r) {
        sim.life.draw(r.batch, 0, r.camera);
        const e = sim.entering;
        if (e) {
          // the door swings open onto a dark hall; the hero steps in and is gone
          const open = Math.min(18, Math.round(e.t * 1.5));
          r.batch.style({ z: 0.4, emis: 0, occ: 0, outline: null });
          r.batch.rect(e.x - 9, GROUND - 30, open, 30, 0x0a0b14);
          if (e.t < 26) HERO.draw(r);
        } else HERO.draw(r);
        sim.life.draw(r.batch, 1);
        sim.life.drawFx(r.fx);
        sim.life.lights(r);
        sim.life.areas(ENV);
      },
      inspect() {
        const A = sim.ctl.anim;
        return {
          x: Math.round(A.x),
          y: Math.round(A.y),
          state: A.state,
          camX: Math.round(sim.cam.x),
          near: sim.near,
          entering: sim.entering?.id ?? null,
          warnings: [...B.warnings, ...sim.life.warnings],
        };
      },
      boxes() {
        const A = sim.ctl.anim;
        return [
          {
            name: "hero",
            role: "hero",
            x: A.x - 8,
            y: A.y - HERO_H - 2,
            w: 16,
            h: HERO_H + 2,
          },
        ];
      },
    };
  }

  const app = await createApp({
    canvas: opts.canvas,
    width: W,
    height: H,
    seed: B.seed,
    scenes: { street },
    initial: "street",
    input: { preset: "platformer" },
    // gi and sun off: their shaders take seconds to link on Direct3D 11 (see engine/README.md)
    // letterbox in the page sky colour (#151b30), so the bars read as more night
    rendererOptions: {
      depth: B.stack.depth,
      nopasses: "gi,sun",
      letterbox: [0.082, 0.106, 0.188],
    },
  });
  return {
    app,
    /** walk to a door or the board by id, and act on arrival @param {string} id */
    walkTo(id) {
      const spot = [BOARD, ...DOORS].find((s) => s.id === id);
      if (spot) current?.walkTo(spot);
    },
    activate: () => current?.activate(),
    reset: () => current?.reset(),
  };
}
