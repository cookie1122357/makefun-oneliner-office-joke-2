"""make.fun entry: The Office One-Liner Open.

Writes one short joke about office life to /output/entry.txt.
"""

import os

ENTRY = "Dave microwaves fish at noon every day, and I hate to say it, but he's the only one here who's ever delivered anything on schedule."

LIMIT = 280


def run() -> None:
    # The gate counts every character, so strip before measuring.
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry must be 1-{LIMIT} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()
