"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

make.fun bounty entry: writes exactly one line of English, 160
characters or fewer, in the printer's own first-person voice, as its
excuse for jamming again at the worst possible moment.

Stdlib only. Fully deterministic: the same line is written every run.
"""

import os

# Final line: the setup is concrete and petty (page 39 of 40, Tray 2,
# the boarding pass from March that was supposedly cleared), the voice
# is the printer's own, and the punchline lands in the back half: this
# machine keeps a grudge longer than it keeps toner.
LINE = (
    "I blinked my orange light and ate page 39 of 40 because Tray 2 "
    "holds the boarding pass you swore you cleared in March, "
    "and I hold grudges longer than toner."
)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
