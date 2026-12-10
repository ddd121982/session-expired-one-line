# Session-expired joke, one line only.
# The setup sounds like a plain system notice. The sting is concrete:
# three hours of work, gone, with nowhere to forward to.
# The punch lands on the last few words, so nothing here gives it away early.
# Length check: the line is 134 characters, inside the 1-199 limit.

JOKE = "Your session has expired. Please log in again. Your three hours of unsaved work have checked out early and left no forwarding address."

from pathlib import Path

def main():
    line = JOKE.strip()
    if not 1 <= len(line) <= 199:
        raise SystemExit(f"entry is {len(line)} chars, must be 1-199")
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line, encoding="utf-8")
    except OSError:
        fallback = Path("./output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(line, encoding="utf-8")

if __name__ == "__main__":
    main()
