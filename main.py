"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes a deterministic BTC price forecast for the 6 Dec 2026 close
to /output/entry.txt. Pure Python stdlib, no network access.
"""

import os

ENTRY = (
    "BTC closes 6 Dec at $52,800. The $50,000 floor held twice after the "
    "Dec 3 flush, liquidations cleared $2.64B of leverage, and weekend "
    "short-covering lifts the bounce \u2014 but quantum-fear headlines cap "
    "the rally below $54,000. Risk: losing $50,000 opens $48,000."
)


def main():
    # Gate check: 1-280 characters, not only whitespace.
    if not (1 <= len(ENTRY) + 1 <= 280) or not ENTRY.strip():
        raise ValueError("entry must be 1-280 characters")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
