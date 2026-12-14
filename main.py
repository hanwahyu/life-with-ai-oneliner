#!/usr/bin/env python3
"""Write the one-liner to /output/entry.txt (deterministic)."""
import os

LINE = (
    "My AI assistant remembers everything I told it in March, "
    "but not four messages ago. Finally, a friend my age."
)


def main():
    text = LINE
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"line is {len(text)} chars, must be 1-140")
    if not text.strip():
        raise SystemExit("line is only whitespace")
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("written entry differs from the line")


if __name__ == "__main__":
    main()
