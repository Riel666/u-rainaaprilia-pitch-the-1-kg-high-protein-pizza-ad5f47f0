"""One short pitch for the 1 kg high-protein pizza recipe, 600 characters at most.

The program writes exactly that text and nothing else to /output/entry.txt.
"""

import os

TEXT = "One kilo of pizza that eats like a cheat meal and works like meal prep: a thin high-protein crust, lean chicken, light mozzarella, and a tomato base that actually tastes like pizza, not punishment. Around 100 grams of protein per kilo, so one bake covers a full training day in four slices you will actually finish. No chalky bars, no dry chicken breast, no second dinner — just a whole pizza, built to be eaten, that happens to hit your macros."


def main():
    assert 1 <= len(TEXT) <= 600, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
