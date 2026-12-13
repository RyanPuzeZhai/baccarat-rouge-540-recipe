"""Entry for the make.fun competition "Baccarat Rouge 540: Write the Home Recipe".

Prints one short DIY recipe recreating the Baccarat Rouge 540 scent at home
from its public notes, and writes it to /output/entry.txt for the make.fun
program/v1 harness.
"""

import os

RECIPE = """A home approximation inspired by Baccarat Rouge 540's public notes (saffron, jasmine, amberwood, ambergris, fir resin, cedar) — not the original formula.

For 10 g of fragrance concentrate, blend: ambroxan 18%, Iso E Super 28%, Hedione 16%, ethyl maltol (10% in DPG) 10%, saffron accord 4%, jasmine absolute (10% in DPG) 5%, cedarwood oil 5%, fir balsam absolute (10% in DPG) 4%, Evernyl 3%, Cashmeran 4%, benzyl salicylate 3%.

Rest the concentrate 7 days in a sealed amber vial, shaking daily. Dilute to 18% in perfumer's alcohol (1.8 g concentrate + 8.2 g alcohol for 10 g), then macerate 3-4 weeks in the dark; the saffron-jasmine sparkle settles into the sweet amber-cedar drydown. Chill-filter if cloudy, bottle, and rest one more week.

Wear 2 sprays max — this style projects hard and turns cloying if oversprayed; it blooms best on skin warmth after 20 minutes. Use only cosmetic-grade materials, check each supplier's IFRA limits for your final dilution, and patch-test before wearing."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()

# Entry for make.fun: Baccarat Rouge 540 home recipe
