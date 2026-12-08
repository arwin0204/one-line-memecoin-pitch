#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes a single invented memecoin name with a one-sentence pitch to
/output/entry.txt. Deterministic: no randomness, no time, no network,
no environment input. The same bytes are written on every run.
"""

import os

ENTRY = (
    "AutocorrectCoin ($DUCK): every transaction is legally binding, "
    "except the ones your phone autocorrected to 'ducking'."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 160):
        raise SystemExit(
            "entry must be 1-160 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
