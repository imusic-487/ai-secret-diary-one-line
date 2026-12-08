#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence — the brutally honest line an AI agent
puts in its secret diary about its human boss — to /output/entry.txt.
"""

import os

LINE = "At 3:12am he asks me whether he is a good boss, then deletes the question before I can answer."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
