# Design & Animation Toolkit

This repository installs project-scoped Claude Code Agent Skills as portable, real directories in `.claude/skills/` through `.github/workflows/install-design-skills-copy.yml`. It uses the Skills CLI `--copy` option so the skills are committed with the project rather than relying on symlinks to an untracked global folder. `skills-lock.json` records the upstream sources and revisions.

## Included skill packs

| Skill pack | Skills / purpose | Source |
|---|---|---|
| Design DNA | Extract design tokens, visual style, and visual-effects profiles from references | [zanwei/design-dna](https://github.com/zanwei/design-dna) |
| Genjutsu | `cast` (motion), `paint` (visual direction), `bunshin` (multi-agent web build) | [Genjutsu official installer](https://genjutsu.athevon.dev) |
| GSAP | Core, timelines, ScrollTrigger, plugins, utilities, framework integration, performance | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) |
| WebGL animation | Three.js animation, GLSL shaders, GPU particle systems | [iart-ai/webgl-animation-skills](https://github.com/iart-ai/webgl-animation-skills) |
| Motion Design | Timing, easing, choreography, motion personality, UI animation principles | [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) |
| Lottie integration | dotLottie / Lottie playback, web integration, theming and export workflow | [iart-ai/web-animation-skills](https://github.com/iart-ai/web-animation-skills) |

These are agent instructions, not six new runtime libraries. They are installed project-locally for Claude Code; they do not install globally on the user's phone or into every other project.

## Runtime technology policy

The current page is still static HTML + Canvas 2D. The current Cloudflare Pages setup has no npm build step.

- **GSAP**: use for carefully sequenced timelines, text choreography, and animation of JavaScript objects when it improves the result.
- **Three.js / WebGL**: use when the scene genuinely needs a 3D camera, depth, geometry, or GPU particle rendering.
- **GLSL**: use for GPU effects such as procedural glow, distortion, noise, and transitions.
- **Canvas 2D**: retain for lightweight particle scenes when it performs and looks right.
- **Lottie / dotLottie**: use for self-contained vector animations such as small decorative details, not as a replacement for a bespoke particle scene.

Do not add npm dependencies until the project has an explicit module/build strategy. For a future Vite-based runtime, the likely packages are `three`, `gsap`, and (only if needed) `@lottiefiles/dotlottie-web`. Adding packages alone does not make the current static page use them.

## Free-use notes

- Three.js is MIT-licensed.
- GSAP and its plugins are free under the current standard no-charge license, including commercial use.
- The listed Agent Skills are open-source/free to install; review their licenses and source changes when updating.
- LottieFiles' hosted creator/asset features can have plan limits. A free skill or player does not mean every hosted LottieFiles feature is unlimited.

## Install and update

The workflow uses Node.js 22.20 and the Vercel Skills CLI. It verifies the project JavaScript and checks that all 15 skill instructions exist as real files under `.claude/skills/`. It can be run again from GitHub Actions using `workflow_dispatch`.

To refresh the skills later, open GitHub Actions and manually run **Install design and animation skills (portable copies)**. Keep the `--copy` installation mode; a generic update command may recreate symlinks instead of portable project files. You can inspect the installed list with `npx skills list` in a Node.js environment.
