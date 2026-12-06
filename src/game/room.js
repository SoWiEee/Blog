// @ts-check
// A subpage room: one 320 x 96 interior with the way back to the street at its left. The plans come from
// art/rooms/make_briefs.py; EXIT here must match the door there (x 14-32, floor 85).
//
// mountRoom() bakes the room and starts the hero: stepping in through the door when the visitor came from the
// street (`entering`), otherwise standing in the room. Clicks walk the hero; the door (click it, or up / Enter at
// it) walks back out and calls onExit when it has closed behind them. Keys are read from the canvas only, so the
// page under it still scrolls with the arrows.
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
  STEP,
} from "./engine/pixelcore.js";
import { END, HERO_H, heroOn, sceneFromPlan } from "./kit.js";

export const ROOM_W = 320;
export const ROOM_H = 96;
const FLOOR = 85;
const EXIT = { x: 23, l: 12, r: 34, top: FLOOR - 33 };
const NEAR = 10;
const STAND = 64; // where the hero stops after stepping in

/**
 * @param {{ canvas: HTMLCanvasElement | null, plan: any, id: string, entering?: boolean,
 *   onNear?: (atDoor: boolean) => void, onExit?: () => void }} opts
 */
export async function mountRoom(opts) {
  const W = ROOM_W;
  const H = ROOM_H;
  const name = `room-${opts.id}`;
  const { B, ART, GRID, ENV, LIGHTS, ground, S } = sceneFromPlan(
    opts.plan,
    W,
    H,
    name,
    { tiles: "boards" },
  );
  const { MAP, HERO } = heroOn(GRID, H);
  const IDLE = createVirtualInput(["left", "right", "up", "down", "jump"]);

  /** @param {any} app */
  function createSim(app) {
    const cam = createCamera({ viewW: W, viewH: H, seed: app.seed });
    const sim = {
      cam,
      world: /** @type {any} */ (null),
      ctl: /** @type {any} */ (null),
      life: /** @type {any} */ (null),
      wind: /** @type {any} */ (null),
      pilot: /** @type {any} */ (null),
      toDoor: false,
      /** the door: ticks since it began opening, coming in or going out */
      door: /** @type {{ way: "in" | "out", t: number } | null} */ (null),
      near: false,
      /** @param {boolean} entering */
      reset(entering) {
        sim.world = createMoverWorld(MAP);
        const x = entering ? EXIT.x : STAND;
        sim.ctl = createPlatformer(sim.world, x - 4, FLOOR - 16, {});
        sim.pilot = entering
          ? createPilot(sim.ctl, [{ to: STAND, tol: 2 }])
          : null;
        sim.toDoor = false;
        sim.door = entering ? { way: "in", t: 0 } : null;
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
          const { name: lname, color, intensity } = LIGHTS[i];
          sim.life.add(
            createLamp({
              x: l.x,
              y: l.y,
              color,
              intensity,
              radius: l.radius,
              model: "steady",
              important: i === 0,
              name: lname,
            }),
          );
        }
        cam.setScene({ pxW: GRID.pxW, pxH: GRID.pxH });
        cam.snap(sim.ctl.body);
      },
      /** @param {number} x @param {boolean} [door] */
      walkTo(x, door = false) {
        if (sim.door?.way === "out") return;
        sim.toDoor = door;
        sim.pilot = createPilot(sim.ctl, [
          { to: Math.max(END + 4, Math.min(W - END - 4, x)), tol: 2 },
        ]);
      },
      leave() {
        if (sim.near && sim.door?.way !== "out")
          sim.door = { way: "out", t: 0 };
      },
      /** @param {number} dt @param {any} input */
      step(dt, input) {
        const { world, ctl, life } = sim;
        const out = sim.door?.way === "out";
        if (
          !out &&
          sim.pilot &&
          ["left", "right", "jump"].some((a) => input.down?.(a))
        )
          sim.pilot = null;
        const p = input.pointer;
        if (p?.pressed && !out && p.x >= 0) {
          const wx = cam.x + p.x;
          const wy = cam.y + p.y;
          const door =
            wx >= EXIT.l && wx <= EXIT.r && wy >= EXIT.top && wy <= FLOOR;
          sim.walkTo(door ? EXIT.x : Math.round(wx), door);
        }
        world.update(dt);
        if (sim.door) {
          sim.door.t++;
          if (sim.door.way === "in" && sim.door.t > 40) sim.door = null;
        }
        if (out) {
          ctl.update(dt, IDLE);
          if (sim.door?.t === 40) opts.onExit?.();
        } else if (sim.pilot) {
          sim.pilot.update(dt);
          ctl.update(dt, sim.pilot.input);
          if (sim.pilot.done) {
            sim.pilot = null;
            if (sim.toDoor) {
              sim.near = true;
              sim.leave();
            }
          }
        } else {
          ctl.update(dt, input);
          if (input.pressed?.("up")) sim.leave();
        }
        const near = Math.abs(ctl.anim.x - EXIT.x) <= NEAR;
        if (near !== sim.near) {
          sim.near = near;
          opts.onNear?.(near);
        }
        HERO.update(dt, ctl.anim, sim.wind.sample);
        life.actor(ctl.body, ctl.anim.vx, ctl.anim.vy);
        life.update(dt, cam);
        cam.update(dt, ctl.body);
      },
    };
    sim.reset(!!opts.entering);
    return sim;
  }

  /** @type {ReturnType<typeof createSim> | null} */
  let current = null;

  /** @param {any} app */
  function room(app) {
    const baked = bakeScene({
      grid: GRID,
      layers: B.stack.layers,
      stages: [ground, ...ART.stages],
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
        app.renderer.preloadPalette(name);
        app.setLayers(baked);
      },
      update(/** @type {number} */ dt) {
        sim.step(dt, app.input);
      },
      time(/** @type {number} */ t) {
        sim.reset(false);
        for (let i = 0, n = Math.round(t / STEP); i < n; i++)
          sim.step(STEP, IDLE);
      },
      render(/** @type {any} */ r) {
        sim.life.draw(r.batch, 0, r.camera);
        const d = sim.door;
        if (d) {
          // the door stands open onto the street's night: closing behind the hero coming in, opening going out
          const open =
            d.way === "in"
              ? Math.max(0, 18 - Math.round(Math.max(0, d.t - 14) * 1.2))
              : Math.min(18, Math.round(d.t * 1.5));
          r.batch.style({ z: 0.4, emis: 0, occ: 0, outline: null });
          r.batch.rect(EXIT.x - 9, FLOOR - 30, open, 30, 0x0a0b14);
          if (d.way === "in" || d.t < 26) HERO.draw(r);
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
          near: sim.near,
          door: sim.door ? `${sim.door.way}:${sim.door.t}` : null,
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
    scenes: { room },
    initial: "room",
    // keys from the canvas only: the page under the room keeps its arrow-key scrolling
    input: {
      preset: "platformer",
      ...(opts.canvas ? { source: opts.canvas } : {}),
    },
    // gi and sun off: their shaders take seconds to link on Direct3D 11 (see engine/README.md)
    rendererOptions: { depth: B.stack.depth, nopasses: "gi,sun" },
  });
  return {
    app,
    leave: () => current?.leave(),
    walkToDoor: () => current?.walkTo(EXIT.x, true),
    reset: () => current?.reset(false),
  };
}
