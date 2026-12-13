"""Potion Hoarder Cliff Review.

A game character reviews the player controlling it: skipped cutscenes,
an inventory of potions saved for a boss that was fled from, and a
repeated cliff-related incident blamed on the character's aim.
"""

import os

ENTRY = "★★☆☆☆ He skipped my tragic backstory, hoarded 400 potions for a boss he fled, then blamed my aim while walking me off the same cliff twice."


def emit(text):
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as out:
        out.write(text)
    os.chmod(target, 0o644)
    print(text)


if __name__ == "__main__":
    emit(ENTRY)
