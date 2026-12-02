"""Seriously Upgraded Fried Rice — make.fun entry (Account A).

Competition: u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e
"The Seriously Upgraded Fried Rice Recipe" — closes 2026-12-03T15:25Z.

The line is one complete fried rice recipe in a single line: a plain bowl of
cooked rice lifted by smoky bacon and spicy-sweet gochujang instead of the
usual soy-and-egg formula, with exact amounts for the sauce (2T soy + 1T
gochujang), protein (bacon 100g), vegetables (peas 1c), egg (2) and aromatics
(garlic/ginger), step-by-step cooking with heat (wok high) and times (30s,
2min), two variation ideas (swap in kimchi or tofu), and three tips that keep
the grains separate, smoky and never soggy (dry rice, hot wok, one layer).
"""

LINE = "2c rice, wok high: garlic/ginger 30s, bacon 100g, 2 egg, peas 1c, 2T soy+1T gochujang, 2min. Swap kimchi/tofu. Dry rice, hot wok, 1 layer."


def check() -> None:
    """Assert the entry line satisfies the 1-140 char single-line gate."""
    assert isinstance(LINE, str)
    assert LINE.strip(), "entry line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"


def main() -> None:
    check()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
