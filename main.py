"""One line excuse entry, assembled from named clauses."""

import os


CLAUSES = {
    "opening": "I'm not keeping you, I'm charging you:",
    "arrival": "you crawled in at 4%,",
    "sleep": "snored through two updates,",
    "consequence": (
        "and unplugging now means facing Monday with one sock, "
        "no keys, and yesterday's personality."
    ),
}


ORDER = ("opening", "arrival", "sleep", "consequence")
MAX_CHARS = 280


def build_line(clauses):
    missing = [name for name in ORDER if not clauses.get(name, "").strip()]
    if missing:
        raise ValueError("missing clauses: " + ", ".join(missing))
    line = " ".join(clauses[name].strip() for name in ORDER)
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry length out of range: %d" % len(line))
    return line


def write_entry(line, target="/output/entry.txt"):
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        destination = target
    except OSError:
        destination = "entry.txt"
    try:
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        if destination == "entry.txt":
            raise
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


def main():
    line = build_line(CLAUSES)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
