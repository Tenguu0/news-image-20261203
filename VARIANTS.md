# VARIANTS.md — Simulation results (Zulfan's "simulate first" rule)

Three compositions were built from the same 3 Dec 2026 story set
(NEWS.md), rendered, and scored by viewing each full-size and at
300 px against the §5 judging criteria. Only the best is kept as
entry.png; the other two renders stay in variants/ for the record.

## Rubric (0-5 each, 30 max)
1. Date huge / unambiguous
2. Breadth: story count + regions
3. Thumbnail legibility at 300 px
4. Sources + CONFIRMED / REPORTED / CLAIMED tags
5. Checklist extras: UTC timeline / map with pins
6. Craft: one clear composition, no garble

## Variant A — FRONT PAGE (dense newspaper, the 27 Nov pattern)
- 14 items, 10 regions. Lead: Iran tanker mine. Rows: Ukraine,
  Epstein Act II, Israel, Nepal, Europe, Mauritania, Cyber, Sport.
  5-item MEANWHILE strip + DATE CHECK + sources line.
- Round 1 defects: row-3/4 headlines overflowed into neighbouring
  columns ("EISENKOT BACK ON TRACK" collided with "FLOOD TOLL
  5,366"; "HAALAND'S 100TH HOME GOAL" clipped). Fixed in round 2
  with an auto-fit headline helper (fit_head); round-2 render is
  clean.
- Scores: date 5, breadth 5, thumbnail 4, sources/tags 4,
  extras 2 (no map, no UTC timeline), craft 4. **Total 24/30.**

## Variant B — MAP LEAD (world map with pins) ★ WINNER
- 16 items, 10 regions. Left: world map with 9 numbered pins
  (Hormuz, Kyiv, Washington, Gaza, Nepal, Mauritania, Paris,
  Beijing, Canada). Right: matching numbered story list. Bottom:
  4 more stories (Sport, Bitcoin, Gemini 4, Gambia marbles).
  3-item MEANWHILE strip (all new items) + DATE CHECK + sources.
- Round 1 defects: continents drawn in a squished coordinate
  system (map looked blobby, pins roughly right); MEANWHILE
  repeated Bitcoin + Kim; Gambia row used the wrong pictogram
  (boat). Fixed in round 2: continents redrawn as lon/lat
  polygons projected with the same formula as the pins (map now
  reads as a real world map, pins land on the right landmasses);
  MEANWHILE replaced with 3 new items (Nvidia, Riyadh, S. Sudan);
  Gambia got a marbles pictogram; pin-8 deck corrected (Pakistan
  PM in Moscow was a second story sharing Beijing's pin — removed,
  noted in NEWS.md only).
- Scores: date 5, breadth 5, thumbnail 5 (map + pins instantly
  readable at 300 px), sources/tags 4, extras 5 (legible world
  map with pins), craft 5. **Total 29/30.**

## Variant C — HERO COVER (one big picture)
- 10 items, 7 regions. Top ~35%: big Hormuz scene (tanker, mine,
  flames) with "MINE IN THE STRAIT" over it. Bottom: 6 story rows
  + 3-item MEANWHILE + DATE CHECK.
- Round 1 defects: the 6 rows overlapped (row pitch 45 px < the
  ~52 px the three text lines need); the mine was clipped at the
  panel edge. Fixed in round 2: hero shortened to 354 px, rows
  re-spaced to 52 px, mine moved fully inside. Round-2 render is
  clean, but the hero is still mostly empty night sky and the
  tanker hull barely reads; breadth is the weakest of the three.
- Scores: date 5, breadth 3, thumbnail 4, sources/tags 3,
  extras 2 (no map, no UTC timeline), craft 3. **Total 20/30.**

## Decision
**Variant B is the entry** (entry.png = variants/variant-b.png,
140,478 bytes, 1024x1024). It beats A on the checklist extras
(map with pins) and thumbnail readability, and beats C on breadth
and craft. A was the safe proven pattern; B is better on every
criterion the judge weighs, with no defect left in the round-2
render.
