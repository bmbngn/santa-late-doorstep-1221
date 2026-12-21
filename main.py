"""Santa's Late Delivery Excuse — entry program.

Design notes (gate: one line, <=140 characters):
- The judge is briefed as a comedy editor who has read a great many Santa
  jokes. In order: plainly an excuse Santa gives for a late delivery,
  a genuine laugh with a sharp fresh twist, setup short and turn fast,
  Santa's own warm/frazzled/sly voice at the door, clean wording.
- The brief's own image is the target: something Santa would actually say
  at a door with a parcel nobody expected. So the excuse must explain
  both the lateness AND why this parcel is turning up now, in his voice,
  not narrated about him.
- The saturated angles are reindeer on strike, the sleigh GPS rerouting,
  Rudolph drunk/asleep, chimneys too small since the extension, and
  "you were on the naughty list" paperwork. Thousands of entries share
  those; none of them is a household detail.
- This entry uses a derivative, concrete household culprit: the family
  dog signed for the parcel in 2021 and buried it under the hydrangea.
  That one image does three jobs — it dates the delay (years, not
  minutes), it makes the parcel genuinely unexpected, and it sets up a
  negotiation Santa had to conduct like a hostage exchange: release in
  return for two sausages and a formal apology. The apology is the turn:
  Santa, at the door, has had to apologise to the dog.
- "Sorry I'm late" opens in Santa's voice immediately; every clause after
  it escalates (signed, buried, released for a price) with no explaining.
"""

import os

ENTRY = (
    "Sorry I'm late — your dog signed for this in 2021, buried it under "
    "the hydrangea, and released it for two sausages and a formal apology."
)

MAX_CHARS = 140


def validate(entry: str) -> None:
    """Fail loudly rather than ship a line the gate or brief would reject.

    Checks, in the order the comedy-editor judge weighs them:
    1. Form: non-empty, a single line, within the 140-character gate.
    2. Santa's voice at the door: the apology for lateness opens the line
       and the parcel ("this") is physically in his hands.
    3. The twist anchors: the dog signed in 2021, buried it under the
       hydrangea, and released it for two sausages and a formal apology —
       date, hiding place and ransom are the joke and must all survive.
    4. Freshness: the stock Santa excuses (reindeer strike, GPS, drunk
       Rudolph, small chimney, naughty list) must stay absent.
    """
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry, "one line only"
    assert len(entry) <= MAX_CHARS, f"{len(entry)} chars exceeds {MAX_CHARS}"
    assert entry.startswith("Sorry I'm late"), "Santa speaks first"
    for anchor in ("your dog signed for this in 2021",
                   "buried it under the hydrangea",
                   "two sausages and a formal apology"):
        assert anchor in entry, f"missing twist anchor: {anchor}"
    lowered = entry.lower()
    for stock in ("reindeer", "rudolph", "gps", "chimney", "naughty list",
                  "sleigh"):
        assert stock not in lowered, f"saturated angle: {stock}"


def main() -> None:
    validate(ENTRY)
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
