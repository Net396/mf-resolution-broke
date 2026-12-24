"""The Resolution I Already Broke: One Funny Line.

One line, at most 160 characters, written to entry.txt.
The line: the doomscrolling resolution, broken four minutes into the year.
"""
import os

# Revised after a local run: 12:04 a.m. is the joke's timestamp.

TEXT = (
    "I swore off doomscrolling in bed, then broke it at 12:04 a.m. "
    "searching how to stop doomscrolling in bed."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
