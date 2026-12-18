"""Velvet Espresso simmer pot: writes the room-scent recipe entry."""

from pathlib import Path

RECIPE_LINES = [
    "Velvet Espresso Simmer Pot (room scent only)",
    "500ml water",
    "12g whole coffee beans, lightly cracked",
    "1 vanilla pod (3g), split and scraped, pod included",
    "4g cocoa nibs or 5g unsweetened cocoa powder",
    "1 cinnamon stick (3g)",
    "6g dried orange peel",
    "10g dark brown sugar",
    "2 green cardamom pods, cracked",
    "1 pinch fine salt",
    "",
    "1. Put everything in a small saucepan with the water.",
    "2. Bring just to a simmer, then keep on the lowest heat, uncovered, for 45-60 minutes; add 100ml hot water if it drops by a third.",
    "3. Cool in the pan; scent lingers as it rests. Reheat once next day, then discard.",
    "",
    "Scent: warm vanilla cream first, then roasted coffee and cocoa, with cinnamon, orange and cardamom keeping it bright, never sweet or heavy. Do not apply to skin or drink; never leave simmering unattended.",
]

# Joined once here so the written entry has no trailing newline.
ENTRY = "\n".join(RECIPE_LINES)


def main() -> None:
    if not 1 <= len(ENTRY) <= 800:
        raise ValueError(f"recipe is {len(ENTRY)} characters, over the 800 cap")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
