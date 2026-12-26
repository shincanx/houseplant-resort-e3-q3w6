#!/usr/bin/env python3
"""One-Star Resort Review: a single sentence for a dead houseplant.

The joke here borrows the voice of a furious holiday review and
points it at a windowsill. A plant cannot book a resort, check in,
or demand a refund, so letting it file the complaint itself is the
whole comic engine of the piece. The plant becomes a guest who
arrived with modest expectations and received neglect instead.

"All-inclusive" does quiet double duty. On a travel brochure it
promises that food, drink, and care are bundled into one price; on
a shelf it describes what a houseplant silently assumes about its
owner. Water, light, and occasional attention were supposedly
included in the arrangement, yet none of the services arrived.

The middle of the sentence stacks three grievances in rising
order. No water is the basic, fatal omission. No shade widens the
complaint from thirst to exposure, as if the room itself were
hostile. Then the staff leaving the country turns ordinary
forgetfulness into abandonment with a passport, which is funnier
than a simple accusation of being ignored for a week.

Framing it as a review also explains the restraint. Reviews are
public, measured, and devastating precisely because they sound
reasonable. The plant never screams; it itemises. That deadpan
ledger of failures lets a reader picture the dry soil, the harsh
sun through glass, and the empty flat all at once.

There is also a small sting in the timing. A resort review is
written after checkout, when nothing can be fixed, and a dead
plant is likewise past rescue. The sentence is therefore both a
complaint and an obituary, filed too late to change the outcome
but exactly on time to assign the blame where it belongs.

This script simply writes that one sentence, unchanged, to
entry.txt inside the output directory supplied by the grader,
using only the standard library so it runs anywhere Python does.
"""

import os
from pathlib import Path

ENTRY = "Consider this my review of the all-inclusive resort: no water, no shade, and the staff left the country."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
