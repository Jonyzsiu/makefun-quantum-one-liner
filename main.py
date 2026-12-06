"""Quantum One-Liner Sprint — a quantum computer answers "how are you?"

The joke is measurement collapse as small talk: every time anyone asks
the machine how it is doing, the act of asking forces it into the one
answer small talk allows, "fine" — and the machine resents the question
for it. First-person voice, no lecture, no cat gag. Written to
/output/entry.txt for the judge.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
MAX_LENGTH = 280

def validate_line(line: str) -> str:
    """Gate guard: the sealed scorer only accepts 1-280 chars of real text."""
    if not line.strip():
        raise SystemExit("line is blank")
    if len(line) > MAX_LENGTH:
        raise SystemExit(f"line is {len(line)} chars, must be 1-{MAX_LENGTH}")
    if len(line) < 1:
        raise SystemExit("line is empty")
    if "\n" in line:
        raise SystemExit("line must be a single line")
    return line


# Beat 1: the setup — being asked collapses the answer.
SETUP = "Every time someone asks how I'm doing, I collapse into 'fine'"
# Beat 2: the turn — the complaint that makes the physics the punchline.
PUNCH = "being measured is the worst part of being quantum"


def build_line() -> str:
    return f"{SETUP} — {PUNCH}."


def main() -> None:
    line = validate_line(build_line())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
