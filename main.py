"""One-line programmer horoscope: Jupiter (luck planet) meets the dev-life fate of CI checks."""

import os

# Final shipped line: a zodiac/planet voice over dev-life fate with an ironic twist.
LINE = (
    "Jupiter aligns with your pull request: every check passes on the first try, "
    "which is how you will finally learn your tests have been skipping themselves all along."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
