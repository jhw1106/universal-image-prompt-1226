"""Write a reusable two-line image prompt to /output/entry.txt.

Line 1 is a prompt that can be pointed at almost any subject: it fixes
light, place, colour and posing, and forces one concrete object into
the frame so the picture feels lived-in rather than rendered.
Line 2 names that forced detail. Total length stays within 140 chars.
"""

import os

PROMPT = (
    "Candid photo of [subject], window light, lived-in place, "
    "a chipped enamel mug in use, true muted colors, no posing"
)
DETAIL = "a chipped enamel mug"


def main() -> None:
    text = PROMPT + "\n" + DETAIL
    assert len(text) <= 140, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
