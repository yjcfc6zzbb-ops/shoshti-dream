# SHOSHO — Particle Worlds

An independent experimental gallery of ten animated scenes:
- Five particle / generative-canvas scenes
- Five black-background fixed-width ASCII scenes
- A Python terminal ASCII preview utility

## Preview locally

Open `index.html` in a modern browser, or serve this folder with any static server.

## Python ASCII gallery

Requires Python 3.9+ and no third-party packages:

```bash
cd python
python ascii_preview.py rose
python ascii_preview.py butterfly
python ascii_preview.py cat
python ascii_preview.py galaxy
python ascii_preview.py rain
```

## Hosting

The site is a static page. Publish the `particle-worlds` folder as its own Pages project / project root. No API keys or secrets are required.

## Notes

The browser version uses Canvas 2D for live particle effects and carefully spaced monospace ASCII layouts. The Python script is a separate terminal preview / ASCII study tool. The visible code panel in the browser is an illustrative source excerpt, not a live Python interpreter.

Cloudflare Pages preview project: `shosho-particle-worlds`.
