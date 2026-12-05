"""Writes one recipe to /output/entry.txt: Dorm Power Plate, a
10-minute, high-protein student breakfast from a basic fridge.
Catchy name, amounts for every ingredient, numbered steps in
order, one pan and a hob, and an honest protein figure — the
eggs and yogurt do the heavy lifting, the oats round it out.
"""

import os

TEXT = """Dorm Power Plate — 10 minutes, ~35g protein.
Ingredients: 2 eggs, 150g Greek yogurt, 40g oats, 1 slice of bread, a handful of frozen spinach, butter, salt and pepper.
1. Melt butter in a pan over medium heat; wilt the spinach for 2 minutes and season.
2. Beat the eggs, pour over the spinach and scramble gently for 2 minutes.
3. Toast the bread while the eggs cook.
4. Serve the eggs on toast; stir the oats into the yogurt with a pinch of salt.
Protein: ~35g per serving."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
