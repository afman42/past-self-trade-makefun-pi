"""Write a single-line warning to a past self before a painful trade."""

import os
from pathlib import Path

ENTRY = (
    "Past self, cancel that 50x DOGE long at $0.68 before Elon’s SNL monologue: "
    "you’re not front-running the joke—you’re the exit liquidity becoming the punchline."
)


def main() -> None:
    """Validate and write the deterministic competition entry."""
    assert ENTRY, "Entry must not be empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "Entry must be one line"
    assert len(ENTRY) <= 200, "Entry must be at most 200 characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

    print(f"{len(ENTRY)} characters")
    print(ENTRY)


if __name__ == "__main__":
    main()
