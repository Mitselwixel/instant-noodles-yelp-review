"""One-line Yelp review spoken by a pack of instant noodles.

Joke mechanism: official Yelp language ("Two stars", "management",
"hopeless place") collides with the 2 a.m. ritual only a noodle pack
knows -- lid peeled halfway, eaten straight from the pot, seasoning
packet skipped. The closing turn reverses the complaint: the hopeless
human still meets this one deadline, the three-minute cook time, so the
low rating reads as exasperated loyalty rather than a whine.

Why two stars and not one: one star would be a verdict, and a verdict
would mean the reviewer never comes back. Two stars is the rating you
leave for a place you keep returning to while complaining about it --
the exact relationship this pack has with its human. He has done this
before, at this hour, in this pot, and the pack knows he will do it
again tomorrow; the missing three stars are the grudge, the two that
remain are the loyalty. That tension is the joke's engine: every
grievance in the middle is also evidence of a routine.

The specific details do the scene-setting a one-liner cannot afford to
spell out. A lid peeled halfway (not torn off) says he follows the
instructions just enough to steam the noodles and no further. Eating
straight from the pot says there is no bowl, no table, no plan --
2 a.m. food eaten standing up. Skipping the seasoning packet is the
deepest cut for a noodle pack: he did not even want the flavour, only
the warm, salty bulk of it, which makes the insult personal rather
than culinary. Each detail is chosen because only the pack itself
would notice and resent it; a human narrator would mention hunger,
the pack mentions being under-seasoned.

The turn at the end reframes all of it. "Hopeless place" sets up a
pure whine, then "yet" pivots: the one deadline this hopeless human
reliably meets is the three-minute cook time. Instant noodles are
usually the symbol of a life with no standards left, so flipping them
into the one appointment he keeps gives the pack a strange pride --
it is, absurdly, the most respected commitment in his life. The line
ends on that pride instead of the complaint, which keeps the voice
fond rather than bitter and lets the two-star rating land as
exasperated loyalty: he is terrible, and he is ours.
"""

import os

ENTRY = (
    "Two stars: management peeled my lid halfway at 2 a.m., ate me straight "
    "from the pot, and skipped the seasoning packet \u2014 hopeless place, yet "
    "I'm the only deadline he ever meets in three minutes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
