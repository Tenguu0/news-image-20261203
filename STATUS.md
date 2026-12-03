# STATUS.md — news-image-20261203

- Bounty: news-image-20261203, $100 top 50 share, FREE.
  Deadline 5 Dec 2026 07:00 WIB (2026-12-05T00:00:00Z).
- Entry: `entry.png` (1024x1024 PNG, 140,120 bytes) — variant B,
  map lead: world map with 9 numbered pins + numbered story list,
  16 dated items, 10 regions. See VARIANTS.md for the simulation
  (A 24/30, B 29/30 winner, C 20/30).
- Build: `python3 build_page.py b entry.png` (PIL + DejaVu,
  deterministic, no network/clock/randomness).
- Ship: `python3 main.py` — validates PNG magic, ≤1 MiB,
  ≤1024x1024, copies to $MAKEFUN_OUTPUT_DIR. Two runs are
  byte-identical (sha256 407aaa78dc9cc96342e71854f83f58a23c6c9c19e63df44a75b8ebeeb86c5d95).
- Kit check (`makefun check --worktree`): 4 passed
  (competition_open, snapshot, license_osi, entrypoint),
  1 failed (transcripts_present — no bundle yet, parent's step),
  5 at-submission items (repo public/push/owner — parent's step).
- NOT submitted, NOT bundled, NOT pushed. Parent previews the
  image to Zulfan first.
