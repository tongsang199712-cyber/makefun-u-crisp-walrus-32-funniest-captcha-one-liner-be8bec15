"""Entry program for "Funniest CAPTCHA One-Liner".

Writes one line a CAPTCHA challenge says to a human trying to prove they
are not a robot, to /output/entry.txt.

The line is fixed and deterministic: no network, no randomness, no input
files. It only has to pass the competition gate (UTF-8 text, 1-200 chars,
a single line).
"""

import os

# The one-liner. The CAPTCHA speaks in its own voice — polite, suspicious,
# faintly smug — and the joke turns on the one thing no human does: read
# the terms of service.
LINE = (
    "Please select every image containing a human who actually reads the "
    "terms of service. Take your time. There are none, and we both know it."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def normalize_line(line):
    """Collapse any accidental internal whitespace to single spaces."""
    return " ".join(line.split())


def validate_line(line):
    """Check the line against the competition gate before writing it."""
    line = normalize_line(line)
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d chars, over the %d-char gate"
            % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, no line breaks")
    if line.strip() != line:
        raise ValueError("entry line must not have leading/trailing whitespace")
    lowered = line.lower()
    if "select" not in lowered or "image" not in lowered:
        raise ValueError("entry must speak as a CAPTCHA: a select-the-images prompt")
    return line


def write_entry(line, path=OUTPUT_PATH):
    """Write the validated line to the output file, readable by all."""
    text = validate_line(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def verify_output(path, expected):
    """Read the output file back and confirm it holds exactly the line."""
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != expected:
        raise RuntimeError("output file does not match the entry line")
    return written


def describe(line):
    """One-line summary of the entry for the run log."""
    words = len(line.split())
    return "%d chars, %d words, gate 1-%d" % (len(line), words, MAX_CHARS)


def main():
    path = write_entry(LINE)
    verify_output(path, LINE)
    print("wrote to %s (%s, verified)" % (path, describe(LINE)))
    print(LINE)


if __name__ == "__main__":
    main()
