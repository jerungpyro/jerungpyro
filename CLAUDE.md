# jerungpyro (GitHub profile README)

The repo GitHub renders on github.com/jerungpyro: `README.md` at the root of the
default branch. It must stay public and keep this exact name. The design is in
`docs/DESIGN.md`; the facts it relies on (name, links, what not to say) are in
`HANDOVER.md`.

## Running and checking

- `python tools/build_assets.py` writes every SVG in `assets/` from the content
  and palette at its top. Change the content there, never the SVGs by hand.
- `python tools/check_profile.py` checks the README, the SVGs and the workflow;
  `--links` also checks every URL online. Run it after any change.
- To see the SVGs: open one in a browser, or put the README's images in a page on
  a dark background. In headless Edge, an SVG inside `<img>` never advances its
  animations: inline it and seek with `document.getAnimations()` to see a frame,
  or force reduced motion to see the still picture.
- Python 3, stdlib only. No other tooling.

## How it is organised

- `README.md`: images and a little Markdown. GitHub strips CSS and JS from it.
- `assets/`: hero, link buttons, project cards, stack card. All generated.
- `tools/`: the builder and the checker. The checker imports the palette from
  the builder, so there is one palette.
- `.github/workflows/snake.yml`: the only Action. Draws the contribution snake
  to the `output` branch every 12 hours and on push to `main`.

## Conventions

- Every SVG stands alone: no `<script>`, `<image>`, `<foreignObject>`, outside
  URLs or web fonts (GitHub's image proxy drops them). System font stacks only.
- Motion is CSS `@keyframes` inside the SVG, with a `prefers-reduced-motion:
  reduce` block that stops it. An element's resting style is its finished state,
  so a still render is a complete picture. Animate only transform and opacity.
- Colours come from `PALETTE` in `tools/build_assets.py`. Panels and buttons use
  an 8 px radius, tags are full pills.
- Full-width images are drawn at `WIDTH` (840, GitHub's profile column), so a
  font-size is what shows on screen. Match GitHub's own text (13-17 px); drawn
  larger and scaled down, everything looked oversized next to the page around it.
  Text in an SVG does not wrap: lock mono text with `textLength`.
- Every image has real alt text; a project card's alt carries its description.
- No em dashes in visible copy. The role line names no employer.
- Commits use conventional prefixes. `main` is live: work on a branch and merge
  when it looks right on GitHub.
