#!/usr/bin/env python3
"""Session-expired one-liner entry for make.fun.

Writes exactly one line to /output/entry.txt.
"""
from pathlib import Path

# Final: critique of draft 2 — the punchline is right, but the "and"
# before it softens the beat. An em-dash gives the final clause its own
# breath, so the joke lands on the last words with a pause first.
LINE = "Your session has expired. Your password survived. Your work didn't. Log in again \u2014 pretend the last hour never happened."

def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
