"""Emit one self-incriminating bug-report subject line.

The reporter blames the app for deleting the wedding photos, then
confesses in the same breath to emptying the trash to make room for
them, with his wife reading the ticket. Deterministic, standard
library only: every run writes the identical line to entry.txt.
"""

import os

LINE = (
    "App deleted our wedding photos when I emptied the trash "
    "to make room for them; my wife is reading this ticket"
)


def checked_line():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8").decode("utf-8")
    return text


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(checked_line().encode("utf-8"))
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
