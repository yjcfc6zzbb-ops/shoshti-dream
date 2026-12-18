# Agent Instructions — Shoushti Dream

## Project truth
- The current production page is a single static `index.html` using Canvas 2D and vanilla JavaScript.
- Cloudflare Pages serves the repository root with no build command.
- Do not claim that the current implementation uses Three.js, WebGL, GLSL, GSAP, or Lottie unless the source code and runtime dependencies have actually been migrated.
- The particle target arrays must be initialized by calling `makeTargets()` before the animation loop starts.

## Scope and safety
- Work only on `build/generative-dream` unless the user explicitly changes the target.
- Never modify `main` or unrelated repositories for this project.
- Do not deploy a change as visually verified merely because a commit or Cloudflare build succeeded.
- Keep changes small, reversible, and scoped to the requested outcome. Do not replace the existing art direction or rewrite the renderer without a clear reason.

## Design workflow
1. If screenshots or URLs are supplied, analyze them with the Design DNA skill before implementation.
2. Define the emotional target, motion personality, timing, easing, and scene choreography before writing animation code. Use the LottieFiles motion-design skill.
3. Use Genjutsu `cast` for a focused interaction/motion pass and `paint` for an approved visual direction. Do not run `bunshin` as an excuse to rewrite the existing site wholesale.
4. Use the GSAP skills for timelines and DOM/object choreography when GSAP is actually appropriate.
5. Use Three.js, GLSL, and particle-system skills only when a real WebGL/3D/GPU scene is required. Preserve Canvas 2D if it already meets the visual and performance target.
6. Use the Lottie animation skill for vector animation assets; prefer dotLottie for new web integrations where appropriate.

## Mobile and quality requirements
- Target iOS Safari and Android Chrome.
- Respect safe-area insets, touch input, device pixel ratio, and `prefers-reduced-motion`.
- Keep a graceful Canvas fallback if WebGL is unavailable.
- Avoid unbounded particle counts, GPU resource leaks, and continuous work while the tab is hidden.
- Run `node tools/verify-project.mjs` after source edits.
- For meaningful visual changes, inspect the actual rendered preview on a narrow mobile viewport and a desktop viewport. If browser inspection is unavailable, state that clearly; do not invent visual QA results.
- Check the bouquet, morph transition, tree, swing, all four seasons, final Arabic line, pause/restart, and touch burst independently.
