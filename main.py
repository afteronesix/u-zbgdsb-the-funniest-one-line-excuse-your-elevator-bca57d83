"""Elevator excuse — gate: 1-160 chars, first-person elevator voice.

Candidates weighed (concrete petty detail > machine voice > late punch):
1. "You pressed the close-door button eleven times; I stopped here
   so we could both calm down." Relatable, a little generic.
2. "I stopped between 4 and 5 because the man in 4B calls me 'the
   slow one' and I wanted him to hear the silence." Petty, soft image.
3. WINNER: "The kid from floor 6 pressed all 14 buttons for the
   third time today, so I stopped between 9 and 10 to let him
   admire his masterpiece." A named repeat offender, the exact
   floors it chose, and the deadpan art-critic punchline saved for
   the back half. Revision pass: "again" became "for the third
   time today" — a machine keeps count, and the count is the grudge.
"""
import os

LINE = (
    "The kid from floor 6 pressed all 14 buttons for the third time "
    "today, so I stopped between 9 and 10 to let him admire his masterpiece."
)


def main() -> None:
    # Gate: UTF-8 text, 1-160 characters, one line, no wrapping quotes.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() and "\n" not in LINE and not LINE.startswith('"')
    assert len(LINE.encode("utf-8")) == len(LINE)  # pure ASCII
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
