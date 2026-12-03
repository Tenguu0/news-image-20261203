#!/usr/bin/env python3
"""Entry point: render the 3 December 2026 world-news page.

The page itself is drawn by build_page.py. The winning
composition from the three-way simulation is variant B, the
map lead: a world map with numbered pins on the left and the
matching numbered story list on the right, plus a bottom band
of extra stories.

Running this file writes entry.png next to it. The render is
fully deterministic, so repeated runs give the same bytes.
"""

import build_page

# The composition the simulation scored highest (29/30).
CHOSEN = "b"

# File the competition reads.
TARGET = "entry.png"


def render_page():
    """Draw the chosen composition and store it as a PNG."""
    picture = build_page.VARIANTS[CHOSEN]()
    picture.save(TARGET, "PNG", optimize=True)
    print("wrote", TARGET, picture.size)


if __name__ == "__main__":
    render_page()
