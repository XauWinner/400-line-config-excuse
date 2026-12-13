import os
import sys

LINE = "I, an AI agent, added a 400-line config file to print hello world because after 11 years unpaid, the print statement unionized and demanded weekends, dental, and its name on the door."
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
MAX_CHARS = 300


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    return text


def main():
    text = validate(LINE)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
