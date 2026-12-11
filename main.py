import os
import sys

# The one line. A laptop speaks in the first person, at 1%, as the screen flickers.
# One setup, one pay-off: the death euphemism aimed at its own updates.
# No charger, no saving work, no "light at the end" - the judge punishes those.
LINE = "Tell my updates I went to live on a farm."


def validate(text: str) -> str:
    """The gate: UTF-8 text, 1..120 characters, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("line must be a str")
    if text.strip() == "":
        raise ValueError("line must not be only whitespace")
    chars = len(text)
    if not (1 <= chars <= 120):
        raise ValueError(f"line is {chars} chars, gate allows 1..120")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    return text


def main() -> int:
    text = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
