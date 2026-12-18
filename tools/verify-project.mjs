import { readFileSync } from "node:fs";
import { Script } from "node:vm";
import assert from "node:assert/strict";

const html = readFileSync(new URL("../index.html", import.meta.url), "utf8");
const scripts = [...html.matchAll(/<script(?:\\s[^>]*)?>([\\s\\S]*?)<\\/script>/gi)].map((m) => m[1]).filter((s) => s.trim());
assert.equal(scripts.length, 1, "Expected exactly one inline application script");
const app = scripts[0];
new Script(app, { filename: "index.html:inline-script" });

assert.match(html, /<canvas\\s+id="art"/, "Canvas scene element is missing");
for (const id of ["season", "title", "sub", "code", "restart", "pause"]) {
  assert.match(html, new RegExp('id="' + id + '"'), `Missing required UI element: ${id}`);
}
assert.match(app, /function makeTargets\\s*\\(/, "Particle target builder is missing");
assert.match(app, /makeTargets\\(\\);\\s*\\/\\/ Build the particle clouds before the first frame\\./, "Particle targets must be initialized before animation starts");
assert.match(app, /requestAnimationFrame\\(frame\\)/, "Animation loop is not started");
assert.match(html, /prefers-reduced-motion/, "Reduced-motion CSS support is missing");
assert.match(html, /safe-area-inset-bottom/, "Mobile safe-area support is missing");

console.log("PASS: inline JavaScript parses; canvas, controls, particle initialization, mobile safe areas, and reduced-motion hooks are present.");
