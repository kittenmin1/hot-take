"""Hot Take entry for make.fun.

One unhedged sentence: a controversial but true take on AI coding
agents. The entry must be UTF-8 text of 1 to 199 characters, not
whitespace-only, with no trailing newline.
"""

import os

ENTRY = "AI coding agents didn't kill code review — they made it the whole job, and nobody reads a 500-line diff anymore; they just merge it and meet the bug in production."


def pick_output():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def main():
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    data = ENTRY.encode("utf-8")
    if len(ENTRY) > 199:
        raise SystemExit("entry is %d characters, over the 199-character limit" % len(ENTRY))
    out = pick_output()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    with open(out, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("verification failed: output does not match entry")
    print("wrote %s (%d characters, no trailing newline)" % (out, len(ENTRY)))


if __name__ == "__main__":
    main()
