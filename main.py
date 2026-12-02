"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line (113 characters) that sells sunscreen to a vampire to
/output/entry.txt. Gate: 1..199 characters of UTF-8 text, not only
whitespace. Standard library only; fully deterministic.

The line: "You've survived stakes, silver, and Van Helsing. Don't let a
sunburn finish the job — SPF 100, daylight approved."
"""

import os

LINE = (
    "You've survived stakes, silver, and Van Helsing. "
    "Don't let a sunburn finish the job — SPF 100, daylight approved."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The gate accepts 1..199 characters of UTF-8 text in /output/entry.txt.
    text = LINE + "\n"
    assert 1 <= len(text) <= 199, len(text)
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back what the grader will read: the file must hold exactly the line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the line"
    # Re-check the gate on the text read back, not just on the constant.
    body = written.strip()
    assert 1 <= len(body) <= 199, len(body)
    assert "\n" not in body, "entry must be a single line"


if __name__ == "__main__":
    main()
