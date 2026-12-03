"""Sorry About the API Bill — make.fun entry.
A one-line apology for a runaway API bill, in exactly 20 words.
Entry verified to contain no double spaces.
This script writes that text to /output/entry.txt exactly as it is, with no trailing newline, and guards every property the competition gate checks.
"""
import os
import stat
ENTRY = "Sorry, I asked the model one small question, it answered with a novel, and your API budget filed for divorce."
OUTPUT_PATH = "/output/entry.txt"
def main() -> None:
    assert ENTRY, "ENTRY must not be empty"
    assert ENTRY.strip(), "ENTRY must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must contain no newline"
    assert len(ENTRY) <= 140, "ENTRY must be at most 140 characters"
    assert len(ENTRY.split()) <= 20, "ENTRY must be at most 20 words"
    assert "  " not in ENTRY, "ENTRY must not contain double spaces"
    data = ENTRY.encode("utf-8")
    assert len(data) == 109, f"ENTRY must encode to 109 bytes, got {len(data)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == data, "written file does not match ENTRY byte-for-byte"
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"expected mode 0644, got {oct(mode)}"
    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} chars): {ENTRY}")
if __name__ == "__main__":
    main()
