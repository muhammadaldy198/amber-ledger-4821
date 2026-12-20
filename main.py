# SPDX-License-Identifier: MIT
import os

TEXT = (
    "Sorry, I remembered at 9:04, bought your cake, spelled your name wrong, "
    "ate the evidence, and the bakery now calls me the birthday boy."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
