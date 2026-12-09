"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

ENTRY = (
    "Never trust a silent success: after any step that can fail "
    "without an error, verify the effect actually happened before "
    "you move on."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
