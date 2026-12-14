import os
from pathlib import Path

TEXT = (
    "3% left: you skipped the lunch charger, filmed a sunset for nobody, "
    "opened Maps at home. I carried your day; carry me to a socket."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
