"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

The entry text is assembled from named parts so each beat of the joke
can be revised on its own: the setup (which subverts the lazy-excuse
expectation), the twist, the concrete image, and the kicker.
"""

# Setup: the speaker did everything right — that is what makes the
# excuse land. The 8:55 clock detail sharpens it: five minutes of
# margin, still not enough.
SETUP = "Sorry — I was awake, dressed, and ready at 8:55, "

# Twist: the blocker is small, determined, and related to the speaker.
TWIST = "but my toddler locked me in the bathroom "

# Concrete image: the single vivid detail the judge can picture.
IMAGE = "and slid a drawing of a key under the door,"

# Kicker: the drawing is captioned, like a verdict. One word, and the
# sentence is over — the payoff arrives inside the same breath.
KICKER = " captioned: 'tomorrow.'"

PARTS = (SETUP, TWIST, IMAGE, KICKER)


def build_entry() -> str:
    """Join the parts into the one-sentence entry."""
    return "".join(PARTS)


def main() -> None:
    text = build_entry()
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
