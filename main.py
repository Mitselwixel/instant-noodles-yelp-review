"""One-line Yelp review spoken by a pack of instant noodles.

Joke mechanism: official Yelp language ("Two stars", "management",
"hopeless place") collides with the 2 a.m. ritual only a noodle pack
knows -- lid peeled halfway, eaten straight from the pot, seasoning
packet skipped. The closing turn reverses the complaint: the hopeless
human still meets this one deadline, the three-minute cook time, so the
low rating reads as exasperated loyalty rather than a whine.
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
