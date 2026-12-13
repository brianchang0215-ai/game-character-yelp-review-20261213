import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ I'm his healer: he hoarded 87 potions, stood in every fire, "
    "died to the same boss 12 times, then blamed lag. Resurrect yourself."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output = output_dir / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
