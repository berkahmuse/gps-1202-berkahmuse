"""Where the GPS Finally Gives Up -- berkahmuse entry.

One spoken line from the navigation device. The comedy is the
device borrowing its own arrival announcement for a place that is
plainly nowhere, then quietly clocking out. It stays in device
voice: flat, procedural, no narrator explaining the joke.

Running this program writes that single line to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "Recalculating... no. You have arrived at wherever this is. "
    "I'm going to sit this one out."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Check the gate: UTF-8, 1-200 characters, one unpadded line."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single unpadded line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate allows %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    text.encode("utf-8")
    return text


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(validate(LINE), encoding="utf-8")
    if target.read_text(encoding="utf-8") != LINE:
        raise RuntimeError("entry.txt readback mismatch")
    print("entry.txt: %d chars, readback ok" % len(LINE))


if __name__ == "__main__":
    main()
