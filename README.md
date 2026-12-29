# JY Not design

Published at design.kinsppl.com. Plain HTML, no build step. GitHub Pages, from the root of `main`.

- `index.html`: the design system for Kinsppl (light) and Bluejesus (dark), every part live
- `css/`, `js/`, `assets/`, `dist/`, `parts.json`, `AGENTS.md`, `tools/`, `old/`: the design system, copied from kinsppl/design-system at 47b837a
- `rules/`: every design rule, made from `rules.json` in the design system
- `laws/`: 119 UX laws (`laws.json` holds the same text as data)
- `kinsdesign/`: the Kinsdesign service page, which was the main page before
- `gate-preview/`: the GATE prototype

The design system is a copy. When kinsppl/design-system changes, run `python3 tools/sync.py <folder of kinsppl/design-system>`.
