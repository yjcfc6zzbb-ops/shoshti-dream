# SHOSHO — Particle Worlds

A standalone, static generative-art gallery dedicated to Shosho.

## Gallery

- 10 Canvas particle worlds: spider lily, butterfly, wish tree, constellation heart, moon over water, velvet rose, nebula, birds at dusk, fireworks, and SHOSHO in light.
- 10 fixed-width ASCII worlds: willow swing, rose, butterfly, cat, galaxy, rain, heart, moonlit castle, ocean, and little home.
- Full-screen scene viewer with restart, next-scene navigation, and close controls.
- Responsive Canvas sizing, a single ResizeObserver per open particle scene, deterministic particle targets, and animation cleanup when a scene closes.
- Honors `prefers-reduced-motion`.

## Preview locally

Open `index.html` in a modern browser, or serve this folder with a static server.

## Smoke test

Run from this folder:

```bash
node --test tests/smoke.cjs
```

The smoke test checks JavaScript syntax, scene catalog counts, navigation wraparound, guarded canvas dimension changes, and observer cleanup. It is a static test, not a substitute for real-device visual testing.

## Python ASCII study

`python/ascii_preview.py` is a separate terminal study utility with all ten ASCII compositions. Example: `python python/ascii_preview.py swing`. It is not executed by the browser and does not power the live page.

## Hosting

Publish this folder as the root of a Cloudflare Pages project. No API keys or secrets are required.
