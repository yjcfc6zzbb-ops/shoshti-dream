# Shosho — Five Months Dream

A separate anniversary experience inspired by the generative-art spirit of Shoshti Dream, not a copy of its scenes or story.

## Product direction
- A mobile-first, Arabic-first interactive art journey for Mohammed and Shosho's five-month anniversary.
- Keep the original `main` branch and the original Shoshti Dream experience unchanged.
- No game avatar, joystick, levels, combat, win/lose loop, or 3D requirement.
- The visitor explores a sequence of living scenes by scrolling, tapping, and discovering hidden interactions.
- Keep the site lightweight and free to host: static HTML/CSS/JavaScript, Canvas 2D where useful, no paid services or build requirement unless justified.
- Support iOS Safari and Android Chrome, safe areas, touch, reduced motion, and graceful fallbacks.

## Visual identity
A different visual language from the original rose-to-seasons journey: a midnight observatory, warm champagne light, deep indigo, soft rose, pearl, and antique gold. Use a recurring visual motif of tiny glowing keys and constellation threads.

## Journey / new experiences
1. **The Five-Month Gate** — an intimate opening scene; a luminous doorway responds to touch and reveals the journey.
2. **Bottle Letters** — floating glass bottles; each opens a short personal letter, with one hidden letter unlocked by discovery.
3. **Shosho's Observatory** — a hand-drawn celestial map; tapping stars reveals small stories and a custom constellation.
4. **Memory Garden** — luminous memory orbs drift among unusual flowers; each orb opens a memory, compliment, or tiny detail.
5. **Our Music Box** — an ornate music box with a custom visual sound-wave / particle response; audio must be user-initiated and optional.
6. **The Five-Month Clock** — a poetic timeline from the first hello through the five-month milestone, with tappable milestones.
7. **Future Ribbons** — floating ribbons carrying wishes, hopes, and future moments.
8. **Secret Doors & Keys** — optional hidden interactions that reward curiosity with bonus notes and tiny visual scenes.
9. **Butterfly Messenger** — a small animated guide that occasionally leads the visitor toward a hidden detail, never blocks reading or navigation.
10. **The Shared Sky Finale** — all discovered lights gather into one final artwork and a closing message.

## Interaction principles
- Every tap has a meaningful response: glow, ripple, particle bloom, reveal, or gentle scene transition.
- Do not make essential content dependent on difficult hidden gestures.
- Provide a visible way to continue and a way to revisit discovered moments.
- Keep text concise, warm, natural Arabic; avoid repetitive pet names.
- Use no fabricated personal memories. Keep editable content in a clearly separated data object so Mohammed can personalize it.

## Quality gates
- Test narrow iPhone-sized and desktop layouts.
- Check touch targets, text contrast, safe-area spacing, keyboard focus, and reduced-motion behavior.
- Pause decorative animation when the page is hidden; cap particle counts on mobile.
- Run the repository verification script after source edits.
- Do not claim visual verification or deployment until the actual preview has been inspected.


## Visual integration update — 2026-12-28

The five-month site now includes an original Canvas 2D seasonal chapter inspired by the visual language of the original Shoshti Dream, while remaining a separate experience.

- A rose bouquet gradually gives way to a willow tree beside a moonlit lake.
- The scene progresses through spring, summer, autumn, and winter as the visitor scrolls.
- A small butterfly, hanging swing, drifting seasonal details, moonlight, and water reflections complete the scene.
- The scene is drawn locally with Canvas 2D and vanilla JavaScript; it adds no animation-library dependency.
- Rendering is paused when the scene leaves the viewport or the document is hidden, uses a capped device-pixel ratio on mobile, and respects reduced-motion preferences.
- Existing anniversary sections and interactions remain intact. The original site's `main` branch and live site are unchanged.

- GSAP 3.13.0 from the official `greensock/GSAP` project is loaded as an optional progressive enhancement for section reveal motion; the Canvas journey and all core interactions continue to work if the library is unavailable. Reduced-motion settings disable these reveals.


## Visual integration update — 2026-12-28 (constellation chapter)

Added a third scroll-led Canvas 2D art chapter to the five-month experience:
- Five wandering lights converge into a flower-like constellation as the visitor scrolls.
- A fine orbital path and observatory dome emerge behind the constellation.
- The completed constellation reveals Shosho's name in a soft central glow.
- Touching the sky launches a small comet-like particle burst.
- The chapter is mobile-first, caps canvas pixel density, pauses outside the viewport / when the page is hidden, and respects reduced-motion preferences.
- The existing seasonal chapter, rose chapter, and all anniversary sections remain in place; this is additive only.
