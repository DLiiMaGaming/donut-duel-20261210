#!/usr/bin/env python3
"""Donut Duel entry: writes one complete donut recipe to /output/entry.txt."""

import os

RECIPE = """UBE COCONUT DONUTS (makes 12)
Dough: 500g bread flour, 60g caster sugar, 8g fine salt, 7g instant yeast, 240ml warm milk (35°C), 2 large eggs (100g), 60g soft butter, 10ml ube extract, 5ml vanilla.
1. Whisk flour, sugar, salt and yeast in a bowl. Add milk, eggs, ube extract and vanilla; mix to a shaggy dough.
2. Knead 8-10 min until smooth, then knead in the butter until elastic and it passes the windowpane test.
3. Cover and proof 60-75 min at 24-27°C until doubled in size.
4. Roll to 1.5cm thick, cut 12 rings with an 8cm cutter and 3cm hole; re-roll scraps once.
5. Proof 30-40 min until puffy; a gentle poke should spring back slowly.
6. Fry in 1L neutral oil at 170-175°C, 60-75 sec per side, until deep golden; drain on a rack 5 min. Done: pale ring around the middle, centre springs back.
Glaze: whisk 60ml coconut milk, 150g icing sugar, 5ml ube extract and a pinch of salt until smooth. Dip warm donuts, sprinkle 30g toasted coconut flakes. Eat within 6 hours."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
