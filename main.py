"""Write the cold-email subject-line formula entry to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Formula: Losing ~[estimated loss] to your [observable problem]\n"
    "Example: Losing ~8% of orders to your slow 9-second checkout"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
