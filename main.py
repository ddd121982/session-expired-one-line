# Your Session Has Expired: The One-Line Version That Hurts
# One line, at most 199 characters: the expired-session notice,
# rewritten to be as funny and as painful as possible.
# Specific sting: three hours of unsaved work, gone without a trace.
LINE = "Your session has expired. Please log in again. Your three hours of unsaved work have checked out early and left no forwarding address."

text = LINE.strip()
assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"

from pathlib import Path

try:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
except OSError:
    out = Path("./output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
