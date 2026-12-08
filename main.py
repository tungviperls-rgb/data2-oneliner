"""Entry for the make.fun bounty "Why Every Variable Is Now data2".

Writes the one-line explanation to $MAKEFUN_OUTPUT_DIR/entry.txt
and prints the same line to stdout. Deterministic: every run
produces byte-identical output.
"""

import os

LINE = (
    "I renamed all 4,096 variables to data2 because Dave's style guide "
    "says names must be short and descriptive, and data2 describes "
    "4,096 variables in just five characters."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    expected = LINE + "\n"
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(expected)
    # Verify the write landed byte-exact before reporting success.
    with open(entry_path, "r", encoding="utf-8") as f:
        assert f.read() == expected, "entry.txt does not match the line"
    print(LINE)


if __name__ == "__main__":
    main()
