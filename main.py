"""The Product Photo Prompt Formula — make.fun entry.

Pure Python standard library, deterministic, no network or input files.
Writes one reusable fill-in prompt formula plus one filled example to
/output/entry.txt. Every photographic decision is a bracketed slot with
a concrete default (product, angle, background, light, lens, style);
the example keeps the template's exact skeleton with the slots resolved
for one small product, so reuse is swapping bracketed words only.
Draft 1 ran 809 characters, over the 780 gate; this revision trims
filler, uses the degree symbol, and spends the saved characters on
slot alternates (flat-lay/straight-on, pastel/stone) that show sellers
the swap. See DRAFTS.md.
"""

import os

ENTRY = (
    "TEMPLATE (swap brackets only): Studio e-commerce photo of "
    "[PRODUCT: colour+material+size], centred, 80% of square frame, "
    "[ANGLE: 45° three-quarter/flat-lay/straight-on], on [BACKGROUND: "
    "seamless white/matte pastel/stone], [LIGHT: large softbox left 45°, "
    "fill card right, rim light behind], [LENS: 85mm f/8, focus-stacked], "
    "[STYLE: premium catalogue, true colour, crisp label], soft "
    "contact shadow; avoid props/hands/text/watermark/distortion.\n"
    "EXAMPLE: Studio e-commerce photo of matte-black 350ml steel "
    "bottle, centred, 80% of square frame, 45° three-quarter, on "
    "seamless white, large softbox left 45°, fill card right, rim light "
    "behind, 85mm f/8, focus-stacked, premium catalogue, true "
    "colour, crisp logo, soft contact shadow; avoid "
    "props/hands/text/watermark/distortion."
)


def check_entry(entry: str) -> None:
    """Guard the brief's hard limits and locked slots before writing."""
    assert 1 <= len(entry) <= 780, len(entry)
    assert len(entry.split()) < 120, len(entry.split())
    for slot in ("[PRODUCT:", "[ANGLE:", "[BACKGROUND:", "[LIGHT:",
                 "[LENS:", "[STYLE:", "EXAMPLE:"):
        assert slot in entry, f"missing {slot} slot"
    # The example must resolve the defaults, not repeat the brackets.
    example = entry.split("EXAMPLE:", 1)[1]
    assert "[" not in example and "350ml" in example


def main() -> None:
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
