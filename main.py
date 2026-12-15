import os
from pathlib import Path

ENTRY = (
    "5:47 PM Friday: 12 lines, 41 of 41 tests, three approvals, "
    "and an on-call rotation of one guy named Dave who is at a wedding."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    if not text or text.isspace():
        raise ValueError("entry is empty")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(text))
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
