import os
from pathlib import Path

ENTRY = "fix(auth): reject expired tokens before login checks"


def main() -> None:
    path = Path(os.environ.get("ENTRY_PATH", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
