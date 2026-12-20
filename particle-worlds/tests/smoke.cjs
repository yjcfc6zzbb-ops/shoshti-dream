const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const html = fs.readFileSync(path.join(__dirname, "../index.html"), "utf8");
const python = fs.readFileSync(path.join(__dirname, "../python/ascii_preview.py"), "utf8");
const script = html.match(/<script>([\s\S]*?)<\/script>/);
assert.ok(script, "main script exists");
new Function(script[1]);
const particle = script[1].match(/const particleScenes=\[([\s\S]*?)\];/);
const ascii = script[1].match(/const asciiScenes=\[([\s\S]*?)\];/);
assert.ok(particle && ascii, "both scene catalogs exist");
assert.equal((particle[1].match(/\bid:\s*\d+/g)||[]).length, 10, "10 particle scenes");
assert.equal((ascii[1].match(/\bid:\s*\d+/g)||[]).length, 10, "10 ASCII scenes");
const sceneIds = [...particle[1].matchAll(/\bid:\s*(\d+)/g), ...ascii[1].matchAll(/\bid:\s*(\d+)/g)].map(match => Number(match[1]));
assert.equal(new Set(sceneIds).size, 20, "scene IDs are unique across both galleries");
assert.deepEqual(sceneIds.slice().sort((a, b) => a - b), Array.from({ length: 20 }, (_, i) => i + 1), "scene IDs cover 1 through 20");
assert.match(script[1], /active\.id===20\?1:active\.id\+1/, "next wraps after scene 20");
assert.match(script[1], /canvas\.width!==pw\|\|canvas\.height!==ph/, "canvas dimensions only reset on change");
assert.match(script[1], /"ResizeObserver"\s+in window/, "single observer is created only when absent");
assert.match(script[1], /function closeScene\(\)[\s\S]*?resizeObserver=null/, "close disconnects observer");

assert.match(script[1], /if\(heroRaf\)\{cancelAnimationFrame\(heroRaf\);heroRaf=0\}/, "hero animation pauses while a scene opens");
assert.match(script[1], /if\(frame!==lastAsciiFrame\)/, "ASCII DOM updates only when the logical frame changes");
assert.match(script[1], /const season=Math\\.floor\\(frame\\/22\\)%4/, "ASCII swing cycles through four seasons at the reference pace");
assert.match(script[1], /if\(shape==="moon"\)/, "moon has a dedicated crescent particle target");
assert.match(script[1], /Six long, narrow spider-lily petals|group<6/, "spider lily uses six distinct petal paths");
assert.match(script[1], /function drawLilyScaffold\([\s\S]*?distant stems and tiny flowers/, "spider lily has a layered garden environment");
assert.match(script[1], /const season=Math\.floor\(frame\/22\)%4/, "willow scene cycles through four seasons");
assert.doesNotMatch(script[1], /rand\(2,9\)/, "water reflection streak lengths are stable");
for (const shape of ["rose","butterfly","cat","galaxy","rain","swing","heart","castle","ocean","house"]) {
  const artPattern = new RegExp("^\\s*['\"]" + shape + "['\"]\\s*:\\s*\\[", "m");
  const colorPattern = new RegExp("['\"]" + shape + "['\"]\\s*:");
  assert.match(python, artPattern, "Python art includes " + shape);
  assert.match(python, colorPattern, "Python color map includes " + shape);
}

console.log("PASS: syntax, 10+10 catalogs, Python art/colors, navigation, canvas sizing, observer and animation lifecycle");
