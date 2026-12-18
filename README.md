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
The main branch now includes a standalone Three.js 3D word-rose experience in `rose.html`, choreographed with GSAP. The original particle-dream experience remains in `index.html`. The rose uses procedural 3D petal geometry with multilingual love phrases mapped onto the petals, layered bloom choreography, gentle camera/flower motion, and a reduced-motion/static fallback. Cloudflare Pages still serves the repository root directly with no build step.

Python provides the optional local preview server. iOS Safari and Android browsers render the scene natively in the browser.
