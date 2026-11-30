#!/usr/bin/env python3
"""Robot vacuum dating bio entry.

Writes one deterministic line — the funniest dating-app bio a robot
vacuum cleaner could post about itself — to /output/entry.txt.
No randomness, no input, no network.
"""

ENTRY = "STATUS: dustbin 87% full, battery 9%, dignity intact. Seeking a human with dirty floors and clean intentions."


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text.strip(), "entry must not be whitespace only"
    out_dir = "/output"
    import os

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
