"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes a single funny line about the moment a phone dies at 1% battery
to /output/entry.txt. Deterministic: byte-identical on every run.
"""

import os
from pathlib import Path

# Final line, chosen over four alternates for the sharpest turn: the
# dramatic goodbye text collapses into how close home actually was.
ENTRY = (
    "At 1% I texted 'if I don't make it, the charger's in my coat' "
    "like a soldier — I was eleven steps from my own front door."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must fit the 1-140 character gate"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
