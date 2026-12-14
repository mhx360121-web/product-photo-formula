#!/usr/bin/env python3
"""The Product Photo Prompt Formula entry.

A fill-in studio e-commerce prompt template plus one filled
example (a ceramic mug), inside 780 characters and 120 words.
"""

import os

ENTRY = (
    "TEMPLATE: Studio photo of [product, material, color] on [surface/background], "
    "[angle], [lens]mm, [lighting], [style], [aspect ratio], centered, generous negative space, "
    "ultra-sharp, true colors, soft shadow, negative: [blur, props, text, watermark, "
    "distorted logo]. EXAMPLE: Studio photo of a matte sage ceramic mug on seamless "
    "warm-white backdrop, 45-degree three-quarter view, 85mm, large softbox left plus "
    "white fill card right, minimalist e-commerce style, 4:5 portrait, centered, generous negative "
    "space, ultra-sharp, true colors, soft shadow, negative: blur, props, text, "
    "watermark, distorted logo."
)

# The sealed gate accepts at most 780 characters and under 120 words.
LIMIT = 780
WORD_LIMIT = 120


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the formula must stay on one line"
    words = len(entry.split())
    assert words < WORD_LIMIT, f"entry has {words} words, not under {WORD_LIMIT}"
    for slot in ("[product", "[angle]", "[lens]", "[lighting]", "[style]", "EXAMPLE:"):
        assert slot in entry, f"formula is missing the {slot} slot"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"entry.txt written: {len(entry)} characters, {words} words")


if __name__ == "__main__":
    main()
