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


def validate(text: str) -> None:
    """Runtime gate: one sentence, 1-200 chars, UTF-8, no padding."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not be blank or padded")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry does not match ENTRY")


if __name__ == "__main__":
    main()
