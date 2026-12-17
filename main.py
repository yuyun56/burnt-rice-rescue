#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes /output/entry.txt: exactly three short English steps that rescue
the edible top layer of a scorched pot of rice, keeping it fluffy and
separate, cutting the burnt smell and keeping charred bits out.
The gate is UTF-8 text of 1 to 280 characters.
"""

import os

ENTRY = """1. Off heat, lid on, rest 5 minutes: steam loosens the top; don't stir smoke through it.
2. Spoon only pale rice into a warm bowl, stopping above the crust; leave dark grains behind.
3. Cover with a damp towel 5 minutes, fluff with a fork. Fluffy, separate, barely smoky."""


def validate(text):
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) != 3:
        raise ValueError(f"entry must be exactly three steps, got {len(lines)} lines")
    for number, line in enumerate(lines, start=1):
        if not line.startswith(f"{number}. "):
            raise ValueError(f"step {number} must start with '{number}. '")
    text.encode("utf-8")
    return text


def main():
    validate(ENTRY)
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    with open(target, encoding="utf-8") as fh:
        validate(fh.read())
    print(f"wrote {len(ENTRY)} characters to {target}")


if __name__ == "__main__":
    main()
