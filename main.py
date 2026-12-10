"""Sauvage at Home: One DIY Recipe.

An original inspired-by formula rebuilding the Dior Sauvage scent at
home from its public notes: Calabrian bergamot on top, Sichuan pepper,
lavender and star anise in the heart, ambroxan and vanilla at the base.
Measurable proportions, mixing order, maceration, dilution, and safety.
"""

import os

RECIPE = (
    "Sauvage at Home — inspired-by EDP, 100 ml at 15%.\n"
    "Top: Calabrian bergamot oil 8 ml. Heart: lavender oil 6 ml, star "
    "anise oil 1 ml, Sichuan pepper CO2 extract 2 ml. Base: ambroxan 1.2 "
    "g, vanilla absolute 2 ml. Carrier: perfumer's alcohol 79 ml.\n"
    "1. Dissolve the ambroxan in the alcohol first, warming the bottle in "
    "a water bath until clear. 2. Add vanilla absolute, then the heart "
    "oils, then bergamot last. 3. Shake and macerate for 4 weeks in a cool "
    "dark place, shaking weekly. 4. Chill-filter through a coffee filter; "
    "the batch is already at 15% — for an EDT, top up with alcohol to "
    "10%. 5. Rest 48 hours before first wear.\n"
    "Safety: patch-test on your inner arm and wait 24 hours; keep away "
    "from flame, the alcohol is flammable; work ventilated; star anise "
    "oil is potent, never exceed the dose; store dark, cool, labelled, "
    "away from children."
)


def build_recipe() -> str:
    """Return the recipe, checking it fits the gate (1-1000 chars)."""
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe must be 1-1000 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_recipe()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
