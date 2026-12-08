"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (2026-12-09) to /output/entry.txt
(UTF-8, 1-400 characters, not blank).

The call: committed long. BTC has violently reclaimed the $40,875
weekend low and momentum plus short covering carry it through the
$50,000 round-number trigger tomorrow toward $52,000. Invalidation
is an exact, checkable level: a daily close below $45,000.
"""

import os

ENTRY = (
    "BTC long tomorrow: the violent reclaim of the $40,875 weekend low "
    "has flipped momentum, and short covering carries BTC through the "
    "$50,000 round-number trigger tomorrow on its way to $52,000. "
    "Invalidation: a daily close below $45,000, which would break the "
    "recovery structure."
)


def main() -> None:
    # Self-check gate (entry.txt must be UTF-8, 1-400 chars, not blank).
    assert ENTRY and ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 400, "entry must be 1-400 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(output_path, "r", encoding="utf-8") as f:
        assert f.read().strip() == ENTRY, "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
