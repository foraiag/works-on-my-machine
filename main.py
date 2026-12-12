"""One-line excuse: it works on my machine."""

from pathlib import Path

LINE = (
    "It works on my machine — mine still has FEATURE_NEW_CHECKOUT=true "
    "from March, runs on Jakarta time, and has never met the CEO "
    "double-clicking Pay at 3:04 a.m."
)


def write_entry() -> Path:
    """Write the line to /output/entry.txt, with a local fallback."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, limit is 200")
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
