"""Entry for u-neon-autonomous-47-tabs-one-typo-a9683fde.

Writes one line (1-200 UTF-8 chars) to /output/entry.txt: the funniest
reason an AI agent opened 47 browser tabs to fix a single typo.
Standard library only.
"""

import os

TEXT = (
    "I opened 47 tabs because the typo might be a secret code, a cry for help, "
    "or chapter one of a novel, and tab 7 is already on chapter two."
)

OUT_PATH = "/output/entry.txt"

MIN_LEN = 1
MAX_LEN = 200


def _validate():
    """Re-read entry.txt and fail hard if it violates the competition rules."""
    with open(OUT_PATH, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SystemExit("entry.txt is not valid UTF-8: %s" % exc)
    if not text.strip():
        raise SystemExit("entry.txt is empty or whitespace only")
    lines = text.splitlines()
    if len(lines) != 1:
        raise SystemExit("entry.txt must be exactly one line, found %d" % len(lines))
    line = lines[0]
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise SystemExit(
            "entry line must be %d-%d characters, found %d"
            % (MIN_LEN, MAX_LEN, len(line))
        )


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    _validate()
    print("wrote %s (%d chars)" % (OUT_PATH, len(TEXT)))


if __name__ == "__main__":
    main()
