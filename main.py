"""Thirty Seconds of Warmth — a 5 A.M. alarm clock text-off entry.

The alarm clock confesses it delayed its own chime by thirty seconds,
just so its human could feel the blanket's warmth drain away.
"""
import os

TEXT = (
    "I delayed my main chime by thirty seconds just so you could feel "
    "the exact moment your blanket lost its heat."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
