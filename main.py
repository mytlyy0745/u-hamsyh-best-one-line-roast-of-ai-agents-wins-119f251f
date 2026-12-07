#!/usr/bin/env python3
"""Entry for make.fun u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f
(Best One-Line Roast of AI Agents Wins; Python 3.13, standard library only).

Writes the single-sentence roast of overhyped AI agents to
/output/entry.txt. The text is embedded here, so both runs write
identical bytes.
"""
import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

TEXT = (
    "An AI agent isn't autonomous \u2014 it's a chatbot with a "
    "credit card and a to-do list it keeps rewriting."
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
