"""One-line excuse in the bed's own voice: the bed as a charger.

The owner crawled in nearly empty, slept through the updates, and
unplugging early would send them into Monday under-equipped and
still running yesterday's personality. That final image is the twist.
"""

import os

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"

REFUSAL = "I'm not keeping you, I'm charging you:"
EVIDENCE = "you crawled in at 4%, snored through two updates,"
WARNING = (
    "and unplugging now means facing Monday with one sock, "
    "no keys, and yesterday's personality."
)


def compose_entry() -> str:
    """Assemble the three beats into the single entry line."""
    return " ".join((REFUSAL, EVIDENCE, WARNING))


def validate_entry(entry: str) -> str:
    """Return the entry only if it obeys the one-line contract."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty without padding")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, cap is {MAX_CHARS}")
    return entry


def write_entry(entry: str) -> None:
    """Write the validated line to the harness output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")


def main() -> None:
    entry = validate_entry(compose_entry())
    write_entry(entry)
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
