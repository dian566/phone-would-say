#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — writes one line, in the phone's
own voice, to /output/entry.txt.

One line, 1 to 200 characters: the funniest thing a phone would say if it
could talk.

The joke's one clear idea: the phone is the only witness to everything its
owner hides — passcode, 3 a.m. searches, the ex's number — and it is also
the only one polite enough never to mention any of it.
"""

import os

ENTRY = "I know your passcode, your 3 a.m. searches, and your ex's number — and I'm still the only one who never brings any of it up."
MAX_LEN = 200


def validate(entry):
    """The gate requires one UTF-8 line of 1 to 200 characters, not only whitespace."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
