#!/usr/bin/env python3
"""Write the one-pound banana cake recipe to /output/entry.txt."""

import os
import sys

VERIFY_GATE_MIN = 1
VERIFY_GATE_MAX = 1000


def verify():
    """Check the written entry against the competition gate: UTF-8 text,
    1-1000 characters, not only white space, byte-identical to RECIPE."""
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert VERIFY_GATE_MIN <= len(text) <= VERIFY_GATE_MAX, (
        "entry length %d outside gate %d-%d"
        % (len(text), VERIFY_GATE_MIN, VERIFY_GATE_MAX)
    )
    assert text.strip(), "entry is only white space"
    assert text == RECIPE, "entry differs from the recipe constant"
    print("verify ok: %d chars, UTF-8, within gate 1-1000" % len(text))

RECIPE = """BANANA CAKE
Flour 1 lb (454 g), butter 1 lb (454 g), sugar 1 lb (454 g), eggs 1 lb (454 g, 9 large), very ripe bananas 1 lb (454 g, 4 mashed). Plus 1 tsp baking soda, 1 tsp baking powder, 1/2 tsp salt, 2 tsp vanilla.
Heat oven to 175 C (350 F). Grease two 9-inch round pans. Cream butter and sugar 3 minutes until pale. Beat in eggs one at a time, then vanilla. Fold in bananas. Sift in flour, soda, powder and salt; stir just until no dry streaks remain. Divide between pans; bake 35-40 minutes until a skewer comes out clean and the top springs back. Cool 10 minutes, then turn out. Moist, tender crumb, smelling of caramel and ripe banana.
Variations: 1) Fold in 100 g dark chocolate chips. 2) Top with cinnamon-walnut streusel before baking.
Tips: 1) Use black-speckled bananas; that is where the flavour lives. 2) Use room-temperature butter and eggs so the cake rises level. 3) Stop stirring the moment the flour disappears; overmixing makes a tough, dry crumb."""


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--verify":
        verify()
        return
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("wrote /output/entry.txt (%d chars)" % len(RECIPE))


if __name__ == "__main__":
    main()
