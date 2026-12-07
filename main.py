"""One-line entry for make.fun bounty
u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40
(One Line Only: The Late-for-Work Excuse Contest).

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only; no network.
Deterministic: the same bytes on every run.
"""

import os

LINE = "Sorry I'm late — my smart fridge locked the door until I confessed the milk expired in 2019."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
