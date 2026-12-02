"""One-Star Reviews of Planet Earth — tournament winner.

Kit: u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b ($2, 1st place only).
Gate: /output/entry.txt must be UTF-8 text, 1-159 characters, not only whitespace.
Rank key: judge win rate (Bradley-Terry over the final heat; Swiss + playoff).
Judge brief, in priority order: (1) reads as a 1-star review OF Planet Earth,
(2) biggest laugh from the observation itself, no shock/slur, (3) a specific,
recognisable complaint — a concrete flaw the reader has met, not a vague
grumble about weather/traffic/Mondays, (4) one tight line with a clear turn,
(5) an angle not seen before that still amuses on a second read.

Candidate tournament (8 lines, pairwise elimination on the judge brief):
1. rent on a rock spinning at 1,000 mph — concrete numbers, but "pay rent to
   sleep on a rock" is a known meme format, low originality.
2. 4.5-billion-year free trial, customer service busy since 4.5 billion BC —
   setup eats half the line, punchline is abstract.
3. free air, free water, 8 billion roommates, still the one doing the dishes —
   relatable, but the dishes joke is about a household, not the planet.
4. landlord charging $2,000/month for a box, "location, location, location" —
   rent joke again, and the complaint is about housing, not Earth.
5. WINNER: 71% undrinkable ocean, sunburn in 20 minutes, neighbour mowing at
   7am on Sundays — three concrete, universally-met planetary flaws, each
   more personal than the last, in a classic 1-star-review voice.
6. 8 billion people, nobody agrees what time it is, sun late every winter —
   time zones are original, but "sun late in winter" is weak physics.
7. 4.5 billion years of practice, still can't keep Wi-Fi up in a thunderstorm —
   modern and concrete, but the complaint is about Wi-Fi, not the planet.
8. brochure promised paradise; fine print said gravity, taxes, 100% chance of
   dying here, would not rebook — strong voice, but "taxes" is a cliche and
   the twist is borrowed from every travel-review joke.

Winner (152 chars): a specific recognisable complaint in triplicate — the
ocean you cannot drink, the sun that burns you in 20 minutes, the neighbour
mowing at 7am on a Sunday — each one a flaw every reader has met, escalating
from planetary scale to the garden next door, in one tight review line.
Pairwise path: 5 beat 8 (specificity over cliche), 3 (planet, not household),
6 (stronger physics), 7 (planet, not Wi-Fi), and 1 and 4 lost on originality
(rent memes); 2 lost on a setup that eats half the line.
"""

import os

ENTRY = "One star. I asked for one habitable planet and got 71% undrinkable ocean, a sun that burns me in 20 minutes, and a neighbour who mows at 7am on Sundays."


def main():
    # Gate mirror: entry must be 1-159 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 159 and ENTRY.strip(), "entry violates gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
