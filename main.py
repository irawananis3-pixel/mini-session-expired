import os
from pathlib import Path

ENTRY = (
    "Your session has expired. Log in again — we saved Tuesday's blank draft, "
    "so the last three hours were just a rehearsal."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
