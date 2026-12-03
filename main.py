"""Houseplant text on day seven: the plastic plant drank, this one watched."""
import os, sys
ENTRY = "Day seven: you watered the plastic plant again. I watched from my dust."
MAX_LEN = 140
MAX_WORDS = 20
REQUIRED_PARTS = ("Day seven", "plastic plant")
ENDING = "dust."
def reject(message):
    """Print the rejection reason to stderr and stop with exit code 1."""
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    """Check the line's size and encoding: non-blank, within limits, one line."""
    if line.strip() == "": reject("entry text is empty")
    if len(line) > MAX_LEN: reject(f"entry text exceeds {MAX_LEN} characters")
    if len(line.split()) > MAX_WORDS: reject(f"entry text exceeds {MAX_WORDS} words")
    if "\n" in line or "\r" in line: reject("entry text must be a single line")
    if any(ord(ch) < 32 for ch in line): reject("entry text contains a control character")
    try: line.encode("utf-8")
    except UnicodeEncodeError: reject("entry text cannot be encoded as UTF-8")
def validate_voice(line):
    """Check the plant's voice: every required part present, landing on ENDING."""
    for part in REQUIRED_PARTS:
        if part not in line: reject(f"entry text must keep {part!r}")
    if not line.endswith(ENDING): reject("entry text must end on the dust")
def check_entry(line):
    """Run every entry check in order; the first failure rejects the entry."""
    validate_shape(line); validate_voice(line)
def emit(path, expected):
    """Write the expected entry bytes to the output path."""
    with open(path, "wb") as fh: fh.write(expected)
def confirm(path, expected):
    """Read the output back and reject it unless it matches byte for byte."""
    with open(path, "rb") as fh:
        if fh.read() != expected: reject("output bytes do not match the entry text")
def main():
    """Validate the entry, write it out, and confirm the written bytes."""
    check_entry(ENTRY)
    expected = (ENTRY + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path, expected); confirm(path, expected)
if __name__ == "__main__":
    main()
