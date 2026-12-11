"""Baccarat Rouge 540: Write the Home Recipe — entry program.

Writes one DIY home recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only.
"""

import os

ENTRY = 'BR540 at home — "Saffron Gold", 40 mL eau de parfum at 20%.\nConcentrate, 8 mL, oils as supplied except where marked 10% — ambroxan 10%: 40 drops; amberwood: 30; fir balsam: 20; cedarwood: 20; jasmine absolute: 15; ethyl maltol 10% (sugar cane): 10; oakmoss 10%: 10; ambergris accord: 10; saffron infusion (10 threads, 24 h, 5 mL alcohol): 5 drops. Buy absolutes from any DIY perfumery supplier.\nOrder: balsam, woods and ambroxan first; jasmine and saffron next; maltol, ambergris accord and oakmoss last. Stir, don\'t shake.\nDilute: pour the 8 mL into 32 mL perfumer\'s alcohol in a 50 mL amber spray bottle. Macerate 28 days in the dark; swirl once a week. Rest 48 hours after diluting before wearing.\nWear: 2 sprays on pulse points, never rub. It has settled when the saffron\'s sharp edge is gone and the dry-down smells like warm sugar on wood. Fridge door, away from heat; keeps 12 months.\nThe sugar cane never sweetens anything — it is what makes the amberwood smell expensive.'

def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
