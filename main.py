#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "One Line, Real Laughs: Life With AI Assistants" ($2, https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589), by @piratedyan-02.
Gate: at most 140 characters, one line, English. 131 characters.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = 'My AI assistant remembers everything except why I opened the fridge, so now we both stand there asking each other what we came for.'

def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry outside gate"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
