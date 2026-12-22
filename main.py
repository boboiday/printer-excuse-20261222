"""Emit one printer excuse to the entry file."""

from pathlib import Path

EXCUSE = (
    "I stopped halfway through your kid's volcano diagram because you "
    "promised me a new roller in March, and I'm done financing your "
    "procrastination."
)


def main() -> None:
    if not EXCUSE.strip():
        raise ValueError("the excuse cannot be blank")
    if "\n" in EXCUSE or len(EXCUSE) > 155:
        raise ValueError("the excuse must stay within the entry limit")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
