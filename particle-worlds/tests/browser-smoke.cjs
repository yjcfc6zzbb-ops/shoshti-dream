const http = require("node:http");
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const { chromium } = require("playwright");

const root = path.resolve(__dirname, "..");
fs.mkdirSync(path.join(root, "test-results"), { recursive: true });
const mime = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript" };
const server = http.createServer((req, res) => {
  const pathname = decodeURIComponent(new URL(req.url, "http://127.0.0.1").pathname);
  const file = path.resolve(root, "." + (pathname === "/" ? "/index.html" : pathname));
  if (!file.startsWith(root + path.sep) && file !== path.join(root, "index.html")) {
    res.writeHead(403).end("Forbidden"); return;
  }
  fs.readFile(file, (err, data) => {
    if (err) { res.writeHead(404).end("Not found"); return; }
    res.writeHead(200, { "content-type": mime[path.extname(file)] || "application/octet-stream" });
    res.end(data);
  });
});

(async () => {
  await new Promise(resolve => server.listen(4173, "127.0.0.1", resolve));
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  const errors = [];
  page.on("pageerror", error => errors.push(error.message));
  page.on("console", msg => { if (msg.type() === "error") errors.push("console: " + msg.text()); });
  try {
    await page.goto("http://127.0.0.1:4173", { waitUntil: "networkidle" });
    await page.screenshot({ path: "test-results/home-mobile.png", fullPage: true });
    assert.equal(await page.locator("#particleGrid .world-card").count(), 10, "10 particle cards render");
    assert.equal(await page.locator("#asciiGrid .world-card").count(), 10, "10 ASCII cards render");

    const particleCards = page.locator("#particleGrid .world-card");
    for (let i = 0; i < 10; i++) {
      await particleCards.nth(i).click();
      await page.waitForTimeout(1900);
      assert(await page.locator("#modal.open").count(), "particle scene " + (i + 1) + " opens; errors=" + errors.join(" | "));
      const canvasState = await page.locator("#sceneCanvas").evaluate(canvas => ({
        width: canvas.width, height: canvas.height,
        cssWidth: canvas.getBoundingClientRect().width,
        cssHeight: canvas.getBoundingClientRect().height
      }));
      assert(canvasState.width > 0 && canvasState.height > 0 && canvasState.cssWidth > 0 && canvasState.cssHeight > 0,
        "particle scene " + (i + 1) + " has a sized canvas");
      await page.locator("#stage").screenshot({ path: "test-results/particle-" + String(i + 1).padStart(2, "0") + ".png" });
      if (i === 0) await page.locator("#modal").screenshot({ path: "test-results/particle-01-full-modal.png" });
      if (i === 0) { const scroll = await page.locator(".code-panel").evaluate(el => ({ overflow: el.scrollHeight > el.clientHeight, top: el.scrollTop })); assert(scroll.overflow && scroll.top > 0, "flower source panel auto-scrolls"); }
      await page.locator("#closeModal").click();
    }

    const asciiCards = page.locator("#asciiGrid .world-card");
    for (let i = 0; i < 10; i++) {
      await asciiCards.nth(i).click();
      await page.waitForTimeout(100);
      assert(await page.locator("#modal.open").count(), "ASCII scene " + (i + 11) + " opens");
      const art = await page.locator("#asciiOutput").textContent();
      assert(art && art.trim().length > 10, "ASCII scene " + (i + 11) + " produces visible art");
      await page.locator("#stage").screenshot({ path: "test-results/ascii-" + String(i + 11) + ".png" });
      await page.locator("#closeModal").click();
    }

    assert.deepEqual(errors, [], "no uncaught browser JavaScript errors");
    console.log("PASS: mobile Chromium visual smoke test — 20 scenes opened and screenshotted, canvas sizing, ASCII output, no page errors");
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
