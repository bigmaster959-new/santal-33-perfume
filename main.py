import os

ENTRY = """Kitchen-Table Sandalwood — inspired by Santal 33's notes, not a copy
100g batch; weigh (0.1g scale) into a clean glass bottle. Potent materials are pre-diluted:
78.5g perfumer's alcohol
2g dipropylene glycol
7g sandalwood oil
3g cedarwood oil
2.5g ambrox (10% ambroxan)
2g iris butter (10%)
2g leather accord
1.5g papyrus accord (cypriol)
1g cardamom oil
0.5g violet leaf absolute (10%)
Total: 100g.

1. Add glycol, ambrox, iris, violet, leather, papyrus; swirl clear.
2. Add sandalwood, cedar, cardamom; pour in alcohol slowly, cap, shake 1 minute.
3. Cure/macerate 4 weeks, cool and dark: shake daily in week 1, then weekly. Cardamom sparkle settles into creamy sandalwood, powdery iris, dry leather.
4. Rest 48 hours, coffee-filter into a spray bottle, label with date.

Patch-test warning: spray a little on your inner elbow, wait 24 hours, and do not wear it if redness, itching or burning appears. Keep from flames/eyes; obey suppliers' skin-use limits.
"""


GRAMS = [78.5, 2, 7, 3, 2.5, 2, 2, 1.5, 1, 0.5]


def main():
    assert sum(GRAMS) == 100
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
