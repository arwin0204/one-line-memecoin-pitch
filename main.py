#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes a single invented memecoin name with a one-sentence pitch to
/output/entry.txt. Deterministic: no randomness, no time, no network,
no environment input. The same bytes are written on every run.
"""

import os

# The entry text: one invented memecoin name plus a one-sentence pitch.
# Kept as a named constant so the exact bytes written never drift.
ENTRY_TEXT = (
    "AutocorrectCoin ($DUCK): every transaction is legally binding, "
    "except the ones your phone autocorrected to 'ducking'."
)


# Output file name, kept as a constant so the write path is spelled once.
OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    text = ENTRY_TEXT
    if not (1 <= len(text) <= 160):
        raise SystemExit(
            "entry must be 1-160 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
