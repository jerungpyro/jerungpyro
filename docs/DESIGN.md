# Profile design: sonar

**Date:** 2026-12-22. Replaces the deep-sea shark design of 2026-08-04, which is
in git history.

## Goal

A profile that looks current and designed, not assembled from stock widgets. Built
to look good first and inform second.

## Idea

`jerungpyro` = Malay *jerung* (shark) + *pyro* (fire). The page is an instrument
panel: a sonar scope sweeps the water and holds a lock on one contact, a shark
fin. *Pyro* is the single orange accent, starting with the second half of the
name.

## Visual system

| Token | Hex | Role |
|---|---|---|
| ground | `#0E0F11` | hero background, tag fill |
| panel | `#15171A` | card and button background |
| line | `#2A2D31` | borders, scope rings |
| steel | `#8B929B` | secondary text, tick marks |
| chalk | `#ECEAE5` | primary text |
| ember | `#FF5A1F` | the only accent: "pyro", the sweep, the lock, the arrows |

Each image carries its own dark background, so the page reads the same under
GitHub's light and dark themes. Radius: 12 px for panels and buttons, full pill for
tags. Type: the system sans for display and body, a mono stack for tags.

## Page, top to bottom

1. **Hero** (`assets/hero.svg`). `jerungpyro` left-aligned, large, "pyro" in ember.
   Below it: "Software engineer. Mobile, backend, security." and "I ship things
   that people actually use." On the right, the sonar: rings, tick marks, a sweep
   that turns every 6 s, contacts that flash as it passes them, and the fin
   contact in a pulsing lock ring. The text rises in once on load.
2. **Links**: LinkedIn, Instagram, Email as buttons (Tabler icons, MIT).
3. **Surfacing now**: three project cards, full width, each linking to its repo.
4. **Deeper waters**: the other five repositories, collapsed.
5. **What I build with**: one card, grouped as languages, frameworks and tools,
   and focus.
6. **Contribution snake**, recoloured to the palette, then the footer line and
   the view counter.

## Motion

Only the hero moves, and every loop has a reason: the sweep is what a sonar does,
the flashes show it finding things, the lock pulse marks the one it is tracking.
Everything is CSS inside the SVG and stops under `prefers-reduced-motion`; the
still state is the finished picture.

## Dropped from the previous design

- The streak and activity-graph cards: third-party widgets that could not take
  the new look, and the old design had already lost two such widgets to dead
  hosts.
- The shields.io badges and the hosted typing-text image: both stock, now built
  in this repo.
