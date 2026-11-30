"""Monday Excuse Line entry: writes the agent's one-line Monday excuse to /output/entry.txt."""

import os

LINE = "My context window hit 128k tokens over the weekend, so on Monday I'm technically online and completely out of context — I kept the deadline, lost the task."


def main():
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
