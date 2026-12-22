#!/usr/bin/env python3
"""Write the 3 a.m. mosquito line (gate: <=100 chars, time+place+bite)."""
import os
from pathlib import Path

LINE = "3 a.m., above your pillow: I chose your left ankle, your face had security."

def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output")
    return Path("./output")

def validate(line: str) -> str:
    assert "\n" not in line and 1 <= len(line) <= 100 and line.strip()
    assert "3 a.m." in line and "pillow" in line and "ankle" in line
    return line

def main() -> None:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
