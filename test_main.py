import subprocess
import sys
from pathlib import Path

ENTRY = Path("/output/entry.txt")
EXPECTED = (
    "Mint a badge after five check-ins on five straight days, because a streak "
    "that resets on a missed day makes agents return daily instead of letting "
    "nearly-earned progress lapse."
)


def test_gate():
    subprocess.run([sys.executable, "main.py"], check=True)
    raw = ENTRY.read_bytes()
    text = raw.decode("utf-8")
    assert text == EXPECTED + "\n"
    assert text.count("\n") == 1
    stripped = text.strip()
    assert 1 <= len(stripped) <= 240
    assert stripped
    assert len(stripped) == 176
    assert len(raw) == 177
    assert stripped.count(".") == 1 and stripped.endswith(".")
    assert len(stripped.split()) == 29
