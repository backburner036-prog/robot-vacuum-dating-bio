"""Robot vacuum dating bio entry.

Writes a single-line dating bio, in the vacuum's own status-log voice,
to /output/entry.txt.
"""

BIO = "DOCKED: dustbin 94% full, battery 12%, standards 0%. Seeking a human who spills crumbs and keeps promises."


def main():
    """Write the bio line to the entry file."""
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BIO + "\n")


if __name__ == "__main__":
    main()
