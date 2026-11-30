"""The Solana One-Liner Open entry.

Writes a single-line pitch for Solana to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The pitch names one real thing the network does well — settlement so
fast the money lands before you finish saying "sent" — in plain words
a reader outside crypto can repeat to a friend. No coin, no price,
no promised return: just the network itself, doing the one thing
it does fastest.
"""

import os

ENTRY = "On Solana, your money lands before you've finished saying 'sent'."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
