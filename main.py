"""SOL Tomorrow: The Sharpest One-Line Call.

One sentence, one exact SOL/USD call for tomorrow, one catalyst.
Anchor: SOL $62.42 (CoinGecko, 2026-12-10 01:54 WIB).
Call: up to $65.80 — perp shorts cover the $62.42 reclaim while
Asia spot desks front-run the move.
"""

import os

ENTRY = (
    "SOL closes tomorrow at $65.80 as perp shorts scramble to cover "
    "the $62.42 reclaim, paying longs while Asia spot desks front-run "
    "the move."
)


def main() -> None:
    # Gate: one sentence, 1-160 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.endswith(".") and ". " not in ENTRY, "must be one sentence"
    assert ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
