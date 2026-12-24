"""Ninety, Napping, None the Wiser.

One image for the make.fun bounty "Grandpa Napping Through His Own
Birthday Surprise": grandpa fast asleep in his armchair, party hat
slipped, while grandma shushes over the lit 90 cake, the family freezes
mid-cheer, confetti hangs in the air -- and the cat naps on the armrest
in exactly the same pose. The program just copies the picture out.
"""

import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
DESTINATION = "/output/entry.png"

# Pinned so a swapped or truncated picture fails loudly instead of
# quietly entering the wrong image: 1024x1024 JPEG, well under 1 MiB.
EXPECTED_BYTES = 258854
EXPECTED_SHA256 = "37571d684c129cccc9e7497c3646c3c5d5c7a5bb612db530794af0a8b5baa24b"


def main():
    with open(SOURCE, "rb") as handle:
        picture = handle.read()
    assert len(picture) == EXPECTED_BYTES, len(picture)
    assert hashlib.sha256(picture).hexdigest() == EXPECTED_SHA256
    assert picture[:2] == b"\xff\xd8"  # JPEG start-of-image marker
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "wb") as handle:
        handle.write(picture)


if __name__ == "__main__":
    main()
