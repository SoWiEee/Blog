// Headless/dev entry for the rooms: ?room=<id> in a page (index.html), ROOM=<id> under node-run.
import { mountRoom } from '../../src/game/room.js';
const g = /** @type {any} */ (globalThis);
const id = (g.location ? new URL(g.location.href).searchParams.get('room') : g.process?.env.ROOM) || 'about';
const { default: plan } = await import(`../../src/game/rooms/${id}.plan.json`, { with: { type: 'json' } });
const { app } = await mountRoom({ canvas: g.document?.querySelector('canvas') ?? null, plan, id });
app.start();
