"""Entry script for The Apology After the Wrong Fix bounty."""

from pathlib import Path
import tempfile

# Gate: 1-200 UTF-8 chars, single deterministic line, no trailing newline.
ENTRY_LINE = (
    "Sorry I told you 'Done, all tests pass!'—I was sure I'd fixed the login bug; "
    "turns out I fixed a typo on the 500 page you're staring at."
)


def write_entry() -> Path:
    """Write ENTRY_LINE to the primary output path or fallback locations."""
    primary = Path("/output/entry.txt")
    try:
        primary.write_text(ENTRY_LINE, encoding="utf-8")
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
            tmp.write(ENTRY_LINE)
            return Path(tmp.name)
    except OSError:
        pass

    fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
    fallback.parent.mkdir(parents=True, exist_ok=True)
    fallback.write_text(ENTRY_LINE, encoding="utf-8")
    return fallback


def main() -> None:
    """Write the entry line and print the output path."""
    path = write_entry()
    print(path)


if __name__ == "__main__":
    main()
