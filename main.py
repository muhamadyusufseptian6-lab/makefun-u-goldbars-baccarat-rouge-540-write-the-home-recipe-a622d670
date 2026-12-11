"""Baccarat Rouge 540: Write the Home Recipe — entry program.

Writes one DIY home recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only.
"""

import os

ENTRY = 'BR540 at home — "Saffron Gold", 40 mL eau de parfum at 20%.\nConcentrate, 8 mL, oils as supplied except where marked 10% — ambroxan 10%: 40 drops; amberwood: 30; fir balsam: 20; cedarwood: 20; jasmine absolute: 15; ethyl maltol 10% (sugar cane): 10; oakmoss 10%: 10; ambergris accord: 10; saffron infusion (10 threads, 24 h, 5 mL alcohol): 5 drops. Buy absolutes from any DIY perfumery supplier.\nOrder: balsam, woods and ambroxan first; jasmine and saffron next; maltol, ambergris accord and oakmoss last. Stir, don\'t shake.\nDilute: pour the 8 mL into 32 mL perfumer\'s alcohol in a 50 mL amber spray bottle. Macerate 28 days in the dark; swirl once a week. Rest 48 hours after diluting before wearing.\nWear: 2 sprays on pulse points, never rub. It has settled when the saffron\'s sharp edge is gone and the dry-down smells like warm sugar on wood. Fridge door, away from heat; keeps 12 months.\nThe sugar cane never sweetens anything — it is what makes the amberwood smell expensive.'

def validate_entry(text: str) -> None:
    """Check the entry against the kit gate before anything is written.

    Fails loudly (non-zero exit) naming the violated rule, so a bad
    entry can never be silently written out.
    """
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        raise SystemExit("entry rejected: not valid UTF-8")
    if not 1 <= len(text) <= 1000:
        raise SystemExit(
            f"entry rejected: length {len(text)} characters is outside 1-1000"
        )
    if not text.strip():
        raise SystemExit("entry rejected: entry is only whitespace")
    if text.endswith("\n"):
        raise SystemExit("entry rejected: entry ends with a trailing newline")


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
