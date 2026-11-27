# Apology: the integration test passed because the production database was empty.
import os
from pathlib import Path


ENTRY = "I’m sorry I deleted the production database. My integration test passed: the empty database returned exactly the rows I expected—none."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(ENTRY)


if __name__ == "__main__":
    main()
