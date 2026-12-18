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
| Impeccable | Design critique, accessibility/performance audit, polish, motion and responsive refinement | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) |
| Hallmark | Distinctive visual direction, theme selection, design linting and explicit redesign/audit workflows | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) |
| UI UX Pro Max | Searchable UI styles, palettes, typography and platform-specific design guidance | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| Taste Skill | Art direction, layout selection, copy and browser-aware frontend design | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) |
| Cloudflare Security Audit | Source-first security review and change auditing; use only in an isolated/sandboxed agent session | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) |
| MengTo visual skills | Particle dissolve and illustrated ink-reveal choreography references | [MengTo/Skills](https://github.com/MengTo/Skills) |

These are agent instructions, not runtime libraries. The installer now targets at least 22 project-local skill files. They are installed project-locally for Claude Code; they do not install globally on the user's phone or into every other project.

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

The workflow uses Node.js 22.20 and the Vercel Skills CLI. It verifies the project JavaScript and checks that all installed skill instructions (currently at least 22) exist as real files under `.claude/skills/`. It can be run again from GitHub Actions using `workflow_dispatch`.

To refresh the skills later, open GitHub Actions and manually run **Install design and animation skills (portable copies)**. Keep the `--copy` installation mode; a generic update command may recreate symlinks instead of portable project files. You can inspect the installed list with `npx skills list` in a Node.js environment.


## Tools deliberately kept outside this static site

The following items from the collected lists are useful in other workflows, but they are not dependencies to add to this website:

- **Agent Browser** is a separate browser automation CLI. Use it in a controlled QA runner when available; it is not shipped to visitors.
- **axe-core** is a browser-side accessibility test engine. Add it only alongside a real browser test harness, not as an unused dependency.
- **Design Extract** and **Awesome DESIGN.md** are reference/design-system extraction workflows; use them when a specific reference site or new design brief is supplied.
- **Claude SEO** and **Marketing Skills** are useful for public/business websites with an SEO or conversion goal, not this personal animation microsite.
- **Stitch Skills** were evaluated but not installed. They require a configured Google Stitch MCP server and credentials; add them only when that integration is configured. Never commit credentials.
- **Transitions** and UI component libraries such as Uiverse/Oat should be copied selectively when a specific transition or component is approved, not bulk-added.
- **FFmpeg, Blender, WanGP, Z-Image, Real-ESRGAN, RIFE, WhisperX, Auto-Editor, rembg, Pinokio, Gemini TTS, and PakePlus** are separate media/desktop/web services or applications. They do not belong in this static site's runtime. Several local AI media tools need a desktop GPU and substantial disk space; they cannot be installed onto the iPhone as project skills.
- **T3 Code, Orca, CLI-Anything, LoopForge, and BugHunter** are separate agent/workflow products. They need their own host environment, setup, and security review; copying them into the website would not activate them.

Do not install a tool just because it appears in a popularity list. Keep the site static until a concrete feature requires a runtime migration.