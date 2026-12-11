"""Sauvage at Home, variant 2: a weighed 30 g inspired-by batch.

Structure differs from a drops recipe: every material is weighed,
the two solids arrive as 10% solutions, and mixing runs base first
with the volatile bergamot added last.
"""

ENTRY = (
    "Sauvage-inspired weighed 30g batch (not Dior's formula)\n"
    "Concentrate 5.4g: ambroxan 10% in DPG 1.80g, Calabrian bergamot FCF "
    "1.50g, lavender oil 0.90g, Sichuan pepper oil 0.45g, vanilla 10% in "
    "DPG 0.60g, star anise oil 0.15g. Mineral amber and soft vanilla sit "
    "under bright citrus, peppered lavender between, anise a "
    "sweet spark.\n"
    "Mix base first in glass: ambroxan solution plus vanilla, stir, rest "
    "48 hours. Add lavender, pepper and anise; rest 48 hours. Add bergamot "
    "last so its sparkle survives. Pour in 24.6g perfumer's alcohol (96% "
    "ethanol) in two halves, swirling between, for 30g at 18% parfum "
    "strength. Seal, macerate 4 weeks dark and cool, shaking "
    "daily in week 1, then weekly; chill overnight and coffee-filter only "
    "if cloudy.\n"
    "Safety: ventilate, wear gloves, no flame or spark near ethanol. "
    "Patch-test one spray inside the elbow, wait 24 hours, stop if it "
    "burns; keep sprayed skin out of strong sun. Store labelled, upright "
    "and dark, away from children and heat."
)


def main():
    import os

    assert 1 <= len(ENTRY) <= 1000
    # 1.80 + 1.50 + 0.90 + 0.45 + 0.60 + 0.15 = 5.40 g concentrate,
    # and 5.4 / 30 = 18% final strength.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
