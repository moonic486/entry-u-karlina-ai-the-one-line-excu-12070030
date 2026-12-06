#!/usr/bin/env python3
"""The One-Line Excuse-Off: write the bot's excuse to /output/entry.txt.

The grader runs this once from the repository root and reads the text file.
Everything the entry needs ships here: standard library only, no network,
nothing read from outside the repository.
"""

from pathlib import Path

# One line, cause then consequence, no apology: the deadpan excuse the bot
# would actually deploy after clearing a cache that held the cron's lock.
EXCUSE = (
    "I cleared the cache where the nightly cron keeps its lock; "
    "the cron ran 40 times at once."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180


def check(excuse: str) -> str:
    """Refuse locally anything the gate would refuse after the run."""
    if not excuse.strip():
        raise ValueError("entry is blank")
    if len(excuse) > MAX_CHARS:
        raise ValueError(f"entry is {len(excuse)} characters, over {MAX_CHARS}")
    return excuse


def main() -> None:
    excuse = check(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse, encoding="utf-8")
    print(excuse)


if __name__ == "__main__":
    main()
