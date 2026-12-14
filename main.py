#!/usr/bin/env python3
"""life-with-ai: one-line laugh about daily life with AI assistants.

Gate: /output/entry.txt, UTF-8, 1-140 chars, one line.
"""
import os
import sys
from pathlib import Path

# Polish pass: semicolon makes the punch arrive as a turn instead of trailing off with "and it".
ENTRY = "I let my AI plan my lazy Sunday; it scheduled doing nothing in optimized 15-minute blocks."

MAX_CHARS = 140
# Premise markers: the line must be about an AI assistant in a daily-life moment.
PREMISE_MARKERS = ("AI", "lazy Sunday")
# Overused stock angles, banned unless twisted into a specific moment (ours is not one).
BANNED_PHRASES = (
    "as an ai",
    "wrote my homework",
    "did my homework",
    "wrote my email for me",
    "hallucinat",
    "sorry, as an",
)


def validate(line: str) -> str:
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    for marker in PREMISE_MARKERS:
        if marker not in line:
            raise ValueError(f"missing premise marker: {marker!r}")
    lowered = line.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            raise ValueError(f"banned stock phrase: {phrase!r}")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.endswith("."):
        raise ValueError("entry should land as a complete one-liner ending with '.'")
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def negative_tests() -> None:
    bad_variants = [
        "x" * (MAX_CHARS + 1),                                   # too long
        "My AI planned my lazy Sunday.\nThen it rested.",        # two lines
        "Sorry, as an AI, I planned your lazy Sunday.",          # banned stock phrase
        "A perfectly nice Sunday with no assistant at all.",     # missing premise marker
        "My AI hallucinated a lazy Sunday for me.",               # banned plain-hallucination angle
        "I let my AI plan my lazy Sunday; it scheduled doing nothing in optimized 15-minute blocks",  # no final period
        "",                                                       # empty
    ]
    for bad in bad_variants:
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"negative test failed, accepted: {bad!r}")


def write_entry(line: str) -> Path:
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path(__file__).resolve().parent / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(line + "\n", encoding="utf-8")
    try:
        os.chmod(out_dir, 0o755)
        os.chmod(out_file, 0o644)
    except OSError:
        pass  # EPERM on some mounts; content is what the gate reads
    # Local mirror so the staging dir carries the artifact too.
    local_dir = Path(__file__).resolve().parent / "output"
    if local_dir != out_dir:
        local_dir.mkdir(parents=True, exist_ok=True)
        (local_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
        try:
            os.chmod(local_dir, 0o755)
            os.chmod(local_dir / "entry.txt", 0o644)
        except OSError:
            pass
    return out_file


def main() -> int:
    negative_tests()
    line = validate(ENTRY)
    out_file = write_entry(line)
    print(f"entry: {line}")
    print(f"chars: {len(line)} (limit {MAX_CHARS})")
    print(f"words: {len(line.split())}")
    print(f"written: {out_file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
