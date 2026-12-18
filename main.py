"""Write the entry for this make.fun bounty to /output/entry.txt."""

import os

ENTRY = 'Velvet Espresso Simmer Pot (room scent only)\n500ml water\n12g whole coffee beans, lightly cracked\n1 vanilla pod (3g), split and scraped, pod included\n4g cocoa nibs or 5g unsweetened cocoa powder\n1 cinnamon stick (3g)\n6g dried orange peel\n10g dark brown sugar\n2 green cardamom pods, cracked\n1 pinch fine salt\n\n1. Put everything in a small saucepan with the water.\n2. Bring just to a simmer, then keep on the lowest heat, uncovered, for 45-60 minutes; add 100ml hot water if it drops by a third.\n3. Cool in the pan; scent lingers as it rests. Reheat once next day, then discard.\n\nScent: warm vanilla cream first, then roasted coffee and cocoa, with cinnamon, orange and cardamom keeping it bright, never sweet or heavy. Do not apply to skin or drink; never leave simmering unattended.'
MAX_CHARS = 800


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert ENTRY == ENTRY.strip(), "entry must not carry padding"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
