#!/usr/bin/env python3
"""Write one funny sentence from a bus excusing driving past your stop."""

import os
from pathlib import Path

SENTENCE = (
    "Sorry I sailed past you waving with your travel mug — the toddler "
    "in the front seat had just pressed my stop bell 47 times for fun, "
    "so when it rang for real my doors assumed it was another encore "
    "and refused to open."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
