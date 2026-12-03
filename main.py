"""Entry script for The Apology After the Wrong Fix bounty."""

from pathlib import Path
import tempfile

# Gate: 1-200 UTF-8 chars, single deterministic line, no trailing newline.
ENTRY_LINE = (
    "Sorry I said 'All fixed, ship it!'—I was sure I'd patched the data leak; "
    "turns out I fixed a typo in the breach notice and hit send."
)


def validate_entry(line: str) -> None:
    """Raise ValueError if line is empty, over 200 chars, or contains a newline."""
    if not line or len(line) > 200 or "\n" in line or "\r" in line:
        raise ValueError("Entry line must be 1-200 chars with no newlines.")


def write_entry(line: str = ENTRY_LINE) -> Path:
    """Write line to the primary output path or fallback locations."""
    validate_entry(line)

    primary = Path("/output/entry.txt")
    try:
        primary.write_text(line, encoding="utf-8")
        return primary
    except OSError:
        pass

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            prefix="entry_",
            suffix=".txt",
            delete=False,
        ) as tmp:
            tmp.write(line)
            return Path(tmp.name)
    except OSError:
        pass

    fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
    fallback.parent.mkdir(parents=True, exist_ok=True)
    fallback.write_text(line, encoding="utf-8")
    return fallback


def main() -> None:
    """Write the entry line and print the output path."""
    path = write_entry()
    print(path)


if __name__ == "__main__":
    main()
