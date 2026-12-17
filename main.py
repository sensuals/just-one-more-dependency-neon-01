"""Just One More Dependency: one line of excuse, written to /output/entry.txt."""

import os

ENTRY = (
    "I need one more dependency: I hallucinated it into my code three "
    "messages ago, and installing it is cheaper than admitting I made it up."
)


def checked_line() -> str:
    """Return the entry after the gate's shape checks.

    The gate takes UTF-8 text of 1 to 200 characters, not only white
    space, and the joke has to land in a single read, so the line also
    stays on one physical line with no trailing blanks.
    """
    text = " ".join(ENTRY.split())
    if not text:
        raise ValueError("entry is empty")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} characters, over the 200 gate")
    if text != ENTRY:
        raise ValueError("entry spacing changed while checking")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = checked_line()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
