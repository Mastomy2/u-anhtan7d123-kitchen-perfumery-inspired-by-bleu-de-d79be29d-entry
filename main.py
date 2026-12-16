"""Kitchen Bleu: a 30 g DIY perfume recipe in grams, inspired by Bleu de Chanel.

Writes the recipe to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
The gate is UTF-8 text of 1 to 800 characters; the recipe is checked
against that before anything is written. No input, no network.
"""

import os

RECIPE = """Kitchen Bleu, 30 g (inspired by Bleu de Chanel)
Weigh oils on a 0.1 g scale. Top: lemon 1.0 g, mint 0.4 g. Heart: grapefruit 1.2 g, ginger 0.6 g. Base: cedarwood 1.2 g, sandalwood 1.0 g, incense 0.6 g. Oils: 6.0 g; add 24.0 g perfumer's alcohol (20% perfume).
Mix: pour alcohol into a clean glass bottle; add base, then heart, then top, swirling after each. Cap and shake 30 seconds.
Rest sealed in a cool, dark cupboard 14 days, shaking gently daily the first week. If cloudy, strain through a coffee filter, then bottle: fresh citrus first, warm woods after.
Patch test: though diluted, dab a pea-size drop on your inner elbow, wait 24 hours, skip if it itches or reddens, and keep off sun-exposed skin for 12 hours."""


# The gram weights in the recipe, by layer of the pyramid. They are
# checked here so the printed recipe can never drift from a blend
# that adds up: 6.0 g of oils in 24.0 g of alcohol is 30.0 g at 20%.
TOP = {"lemon": 1.0, "mint": 0.4}
HEART = {"grapefruit": 1.2, "ginger": 0.6}
BASE = {"cedarwood": 1.2, "sandalwood": 1.0, "incense": 0.6}
ALCOHOL_G = 24.0


def check_weights():
    oils = sum(TOP.values()) + sum(HEART.values()) + sum(BASE.values())
    assert abs(oils - 6.0) < 1e-9, oils
    assert abs(oils + ALCOHOL_G - 30.0) < 1e-9
    assert abs(oils / 30.0 - 0.20) < 1e-9
    # The base anchors the blend: it is the heaviest layer.
    assert sum(BASE.values()) > sum(HEART.values()) > sum(TOP.values())
    for layer in (TOP, HEART, BASE):
        for name, grams in layer.items():
            assert f"{name} {grams:.1f} g" in RECIPE, name


def main():
    check_weights()
    text = RECIPE + "\n"
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
