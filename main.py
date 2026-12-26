"""My Houseplant Died, One Sentence: Its Funniest Excuse.

The judge compares single sentences pairwise, in this order:
on-subject (a houseplant's excuse to its owner for dying while the
owner was on holiday), laugh-out-loud surprise, the plant's own
petty/wounded voice about water, sunlight or neglect, one clean
sentence that lands fast, and fresh specific wording instead of
stock plant puns.

Drafts considered and rejected:
- Blinds closed against burglars, so nobody knew the plant was
  dying either: neat logic, but only a polite smile, and the
  plant's voice is too detached.
- A two-week holiday watering plan of one ice cube, answered
  with one brown leaf as a souvenir: elegant parallel, but the
  laugh is crafted rather than sharp.
- A souvenir cactus in the suitcase proving the plant had
  already been replaced: wounded and personal, but the timeline
  (seeing the suitcase after dying) invites a quibble.
- A house-sitter watering the plastic fern twice: visual, but
  the house-sitter, not the owner, carries the blame.

Chosen angle: the household hierarchy. The cat is a family
member with equipment and a schedule; the plant is furniture
with a sticky note. The contrast is instantly recognisable
and the neglect is explicit (no water).

Revision after testing the first draft (143 characters): that
version listed a camera beside the daily video calls, which
is redundant and slows the setup, and ended on a sticky note
saying 'be good', a generic punch that wastes the water
irony. The final line cuts the camera, leaving a clean two
against two (automatic feeder and twice-daily video calls,
counted exactly, as only a wounded plant would, versus no
water and a sticky note), and the note now carries the
owner's own words, 'stay hydrated', as the last-word punch:
advice the plant was physically unable to follow, from the
one person who could have made it possible.
"""

import os

SENTENCE = (
    "While you were on holiday, the cat got an automatic feeder "
    "and twice-daily video calls; I got no water and a sticky note "
    "saying 'stay hydrated.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
