# DESIGN.md — Thursday 3 December 2026

Judge: z-ai/glm-5.3-flash, pairwise, no news feed. It weighs, in
order: (1) one day's news, date named; (2) selection + breadth
across regions and fields; (3) readability from the image alone;
(4) faithfulness, no hype/speculation as fact; (5) craft, legible
at ~300 px, no garbled text. Winner pattern (research §5): date
huge, max dated stories + regions, per-story source +
CONFIRMED/REPORTED/CLAIMED tags, UTC timeline, legible world map
with pins, date-check box excluding non-day items; <=1 MiB,
<=1024x1024, deterministic.

## The three variants (simulation, per Zulfan's rule)

All three share: 1024x1024, "THE GLOBAL HERALD" masthead, the date
"THURSDAY, 3 DECEMBER 2026" as the biggest line after the masthead,
a markets strip, a DATE CHECK line, and a sources line. All pictures
are flat procedural pictograms drawn in code — no photos, no
network, no randomness, no clock.

### Variant A — FRONT PAGE (dense newspaper; the proven 27 Nov pattern)
Lead picture left + text right (IRAN tanker mine), then 2-col row
(UKRAINE, USA-EPSTEIN), then two 3-col rows (ISRAEL, NEPAL,
EUROPE / MAURITANIA, CYBER, SPORT), then a 5-item MEANWHILE strip.
14 items, 10 regions. Strength: maximum breadth + density, the
layout that already placed on 27 Nov.

### Variant B — MAP LEAD (world map with pins)
Left ~55%: simplified world map with 9 numbered pins (Hormuz,
Kyiv, Washington, Gaza, Nepal, Mauritania, Paris, Beijing,
Ottawa). Right ~45%: numbered story list, one headline + one-line
deck each. Bottom band: 4 more short stories (sport, markets,
tech, Gambia) + DATE CHECK. 13 items, 10 regions. Strength: the
checklist's "legible world map with pins" is the hero; every story
is geographically anchored.

### Variant C — HERO COVER (one big picture)
Top ~52%: one big Hormuz scene (tanker, mine, flames, Brent
ticker) with the headline "MINE IN THE STRAIT" over it. Bottom:
6 compact story rows with small pictograms (UKRAINE, EPSTEIN,
ISRAEL, NEPAL, SPORT, MARKETS). DATE CHECK + sources. 7 items,
6 regions. Strength: single clear composition, most legible at
thumbnail. Weakness: least breadth — the criterion the judge
weighs second.

## Scoring rubric (0-5 each, 30 max)
1. Date huge / unambiguous
2. Breadth: story count + regions
3. Thumbnail legibility at 300 px
4. Sources + CONFIRMED / REPORTED / CLAIMED tags
5. Checklist extras: UTC timeline / map with pins
6. Craft: one clear composition, no garble

Scored by viewing each render full-size and at 300 px. The best
variant becomes entry.png; the others stay in variants/ for the
record.
