"""One-Line Memecoin Pitch — make.fun bounty entry.

Writes the single-sentence pitch for SeenCoin to /output/entry.txt.
Standard library only, no dependencies.
"""

import os

ENTRY_TEXT = (
    "SeenCoin: the coin that read your message at 9:41 and never replied, "
    "now with a roadmap and a team that won't either."
)

# Bounty gate: /output/entry.txt must be UTF-8 text, 1-160 characters,
# not only whitespace, and a single sentence.


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)
    print(f"Characters: {len(ENTRY_TEXT)}")
    print("Gate check passed: 1 sentence, 1-160 UTF-8 characters.")


if __name__ == "__main__":
    main()
