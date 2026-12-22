"""Write the entry recipe for the inspired-by J'adore perfumery bounty.

One original kitchen-table recipe built only from the public notes:
pear, melon, magnolia, peach and citrus on top; jasmine, lily-of-the-
valley, tuberose, freesia, rose, orchid, plum and violet in the heart;
musk, vanilla, cedar and blackberry at the base. Every ingredient is
weighed in grams for one 30.0g bottle on a 0.1g scale, strong materials
as 10% stocks so nothing needs a finer scale. The program writes the
recipe to entry.txt in the output directory, byte for byte the same on
every run, inside the 900-character gate. Standard library only.
"""

import os

ENTRY = """Golden Hour, J'adore-inspired, original from public notes: 30.0g, ~14%, 0.1g scale, all grams. 10% stock = 1.0g + 9.0g perfumer's alcohol.
Base: musk 0.8, vanilla 0.6, cedar 10% 0.8, blackberry 10% 0.6.
Heart: jasmine 0.6, lily-of-the-valley 10% 0.8, tuberose 0.3, freesia 10% 0.6, rose 0.4, orchid 10% 0.6, plum 10% 0.6, violet 10% 0.6.
Top: pear 10% 0.8, melon 10% 0.6, magnolia 0.3, peach 10% 0.6, mandarin 0.4, bergamot 0.4. Alcohol 19.6 last.
Weigh base into clean glass, swirl; add heart, then top, taring between each. Add alcohol, cap, shake 1 minute, label ingredients/date.
Macerate cool and dark 14 days, shake daily week 1; cure 7 days, coffee-filter if cloudy.
Patch-test 1 spray inside elbow, wait 48 hours; stop if red/itchy. Flammable: no flame/children/eyes; obey suppliers' IFRA limits.
Miss-fix: too sharp, rest 1 week; too sweet, +0.2g cedar 10%, wait 3 days."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(ENTRY) <= 900:
        raise ValueError("recipe must be 1 to 900 characters")
    if not ENTRY.strip():
        raise ValueError("recipe must not be only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Do not chmod the output directory: the grader owns it.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(DESTINATION, 0o644)
    except PermissionError:
        pass
    print("wrote {} ({} characters)".format(DESTINATION, len(ENTRY)))


if __name__ == "__main__":
    main()
