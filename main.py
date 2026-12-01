#!/usr/bin/env python3
"""Tamarind Peanut Tofu Noodles — make.fun entry.

Writes one complete upgraded instant-noodle recipe to /output/entry.txt:
exact amounts for the broth boost, protein, vegetables, egg and toppings,
timed cooking steps with heat levels, two variations and three tips for a
rich, balanced bowl that does not go soggy.

Stdlib only. Deterministic: the same text on every run, no network,
no input files, no randomness.
"""

import os

ENTRY = """Tamarind Peanut Tofu Noodles (1 pack, serves 1, 12 min)
Broth: 1 tbsp peanut butter + 2 tsp tamarind + 1 tsp soy sauce + 1 tsp brown sugar + 1/2 tsp chilli flakes + 380 ml water; use half the pack seasoning.
Protein: 100 g firm tofu, 1 cm cubes.
Veg: 60 g bok choy + 30 g sprouts + 30 g carrot sticks.
Egg: 1 egg, soft-boiled.
Top: 1 tbsp crushed peanuts + 1 tbsp coriander + 2 lime wedges.
Cook: 1) Rolling boil: egg 6 min 30 sec, cool, peel, halve. 2) Medium heat: whisk peanut butter, tamarind, soy, sugar, chilli, half seasoning in 380 ml water, simmer 2 min. 3) Rolling boil: noodles 2 min, add tofu, carrot, bok choy stems, 1 min more. 4) Off heat: add leaves, sprouts, rest 30 sec. Top with egg, peanuts, coriander, lime.
Variations: 1) Swap tofu for 6 prawns, simmer 2 min till pink. 2) Stir in 1 tsp coconut milk powder for creamier broth.
Tips: 1) Rich: whisk peanut butter into warm water to emulsify. 2) Balanced: add lime a wedge at a time. 3) Not soggy: sprouts off heat stay crisp."""

MAX_CHARS = 1000


def build_entry():
    """Return the recipe text after checking it against the gate.

    Beyond the sealed gate (UTF-8 text of 1 to 1000 characters, not only
    white space), the recipe must name every part the brief asks for:
    broth, protein, vegetables, egg, toppings, timed steps, variations
    and tips. A missing part fails loudly here instead of silently
    reaching the judge incomplete.
    """
    text = ENTRY
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1-1000 characters, got %d" % len(text))
    for marker in ("Broth:", "Protein:", "Veg:", "Egg:", "Top:",
                   "Cook:", "Variations:", "Tips:"):
        if marker not in text:
            raise SystemExit("entry is missing its %s section" % marker)
    return text


def main():
    """Validate the entry, then write it to /output/entry.txt."""
    text = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
