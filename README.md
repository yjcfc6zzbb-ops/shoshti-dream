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
Python provides the local preview server. The real-time scene runs in the browser using JavaScript, Three.js, and custom GLSL shaders. This is intentional: iOS and Android browsers render WebGL directly, while Python is not a native browser graphics runtime.
