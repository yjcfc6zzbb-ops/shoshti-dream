# Shoushti Dream

A mobile-first generative-art experience made as a personal gift.

## What is in the first build
- A flower bouquet and willow tree built from procedural point clouds.
- A real-time particle morph from the bouquet into the tree.
- A moonlit lake, a pendulum swing, a drifting butterfly, glowing particles, and seasonal color moods.
- Touch interactions that release small light bursts.
- Arabic copy and a mobile-first layout.

## Run locally
The site is static. From the project root run:
```bash
python tools/serve.py
```
Then open `http://127.0.0.1:8000`.

## Deploy
Deploy the repository root to Cloudflare Pages with no build command.

## Technology
The current deployed scene is a static HTML page using **Canvas 2D and vanilla JavaScript** for its particle animation. It has no npm build step and Cloudflare Pages serves the repository root directly. Three.js, GLSL shaders, GSAP, and Lottie are available as future toolkit options, but are not yet runtime dependencies in this build.

Python provides the optional local preview server. iOS Safari and Android browsers render the scene natively in the browser.
