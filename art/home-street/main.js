// Headless entry for pixelcore's node-run.mjs: the street lives in src/game/street.js.
import { mountStreet } from '../../src/game/street.js';
const { app } = await mountStreet({ canvas: null, width: 320 });
app.start();
