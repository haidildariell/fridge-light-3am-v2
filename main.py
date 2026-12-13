"""Your Fridge Light Saw Everything at 3 A.M. — one line, spoken by the light."""

import os

# The four beats the judge brief asks for, in order:
SCENE = "3 a.m., last gyoza, chewed sideways: "          # concrete leftover
EXCUSE = '"Marjorie must have eaten the other eleven." '  # mumbled mid-bite
BLAME = "Breakfast will hang that on Marjorie. "          # who takes the fall
TURN = "I burn all night over the empty tray."            # final-clause turn

LINE = SCENE + EXCUSE + BLAME + TURN


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
