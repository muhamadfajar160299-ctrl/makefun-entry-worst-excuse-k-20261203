#!/usr/bin/env python3
"""Write the competition entry: one funny excuse for replying 'k'."""
import os

ENTRY = "I read all three paragraphs twice, drafted a heartfelt reply in my head, then my phone died mid-sentence and came back to life just long enough to send 'k'."

def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry {len(text)} chars, gate is 1-280"
    assert "\n" not in text, "entry must be one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)

if __name__ == "__main__":
    main()
