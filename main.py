"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line, at most 160 characters: a 3-ingredient home recipe
that tastes expensive, to /output/entry.txt.
"""

import os

LINE = (
    "Spaghetti, butter, lemon: pull pasta shy of done, finish in "
    "browned butter with starchy water, add zest and juice off "
    "heat — glossy, nutty, restaurant-bright."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
