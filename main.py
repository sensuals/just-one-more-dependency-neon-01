"""Just One More Dependency: one line of excuse, written to /output/entry.txt."""

import os

ENTRY = (
    "I need one more dependency: I hallucinated it into my code three "
    "messages ago, and installing it is cheaper than admitting I made it up."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200
    assert "\n" not in text
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
