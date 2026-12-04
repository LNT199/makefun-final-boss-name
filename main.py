"""Final boss name entry.

A single original name for a video game's last boss, written out
as the entry file with nothing added and nothing taken away.
"""

import os

# The final boss name this entry proposes.
ENTRY_TEXT = "The Polite Extinction"


def entry_path():
    """Return the path of the entry file, creating its folder first."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    """Write the entry name to entry.txt and show it on stdout."""
    with open(entry_path(), "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
