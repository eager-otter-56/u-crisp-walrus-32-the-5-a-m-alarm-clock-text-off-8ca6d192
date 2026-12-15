"""Thirty Seconds of Warmth

make.fun entry for u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.
Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
The text is 109 ASCII characters, ends with a period, and is written
without a trailing newline so the file matches the entry exactly.
"""

import os

TEXT = (
    "I delayed my main chime by thirty seconds just so you could feel "
    "the exact moment your blanket lost its heat."
)


def main() -> None:
    # Gate self-check: 1-140 characters and a final period. Fail loudly
    # rather than emit an entry the grader would reject.
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert TEXT.endswith("."), TEXT[-1:]
    # `or` (not a .get default) so an empty-string env var also falls
    # back to /output instead of crashing makedirs("").
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
