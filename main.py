"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the toilet.

The market today, Sunday 6 December 2026, is a liquidation flush.
Bitcoin fell to $41,666 on Friday, its lowest print since February
2024, down about 25% in a week and roughly 64% from its October
all-time high. In 24 hours $3.62 billion of leveraged positions
were force-closed — $2.36 billion of it in a single hour — wiping
out 497,530 traders, and the Fear & Greed index hit 4, a record
low. Traders call that a flush, and a flush is what the toilet
says: the whole market went down it. No chart emoji, no red
arrow, no melting face could be any other day's pick; this glyph
is only today's.

Python 3 standard library only. Deterministic: the same bytes on
every run.
"""

EMOJI = "\U0001F6BD"  # TOILET — the market got flushed.


import hashlib
import os
import sys


def resolve_output_path():
    """Output dir from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    # The gate: 1 to 280 characters, not only whitespace. A single
    # emoji is exactly one character; the brief also demands one
    # emoji and nothing else, so anything but exactly this glyph
    # is a bug, not a fallback.
    if len(EMOJI) != 1 or EMOJI.isspace():
        print("error: entry must be exactly one emoji", file=sys.stderr)
        sys.exit(1)

    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EMOJI + "\n")

    # Confirmation: read the file back and verify it holds exactly
    # the emoji we meant to write, then report its sha256 so any
    # later run can be checked byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != (EMOJI + "\n").encode("utf-8"):
        print("error: entry.txt does not match the intended emoji",
              file=sys.stderr)
        sys.exit(1)
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote 1 character ({EMOJI}) to {path}")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
