"""The filled brand card says what the script says."""
import pathlib
import re
import subprocess
import sys

SKILL = pathlib.Path(__file__).resolve().parents[1] / "skills" / "brand-lead-agent"


def run(*a):
    return subprocess.run([sys.executable, "-I", str(SKILL / "scripts/contrast_check.py"), *a], capture_output=True, text=True, cwd=SKILL)


def test_card_and_palette_agree():
    card = (SKILL / "references/filled-brand-card.md").read_text()
    pal = (SKILL / "assets/palette.txt").read_text()
    for name, value in re.findall(r"^(\w+) (#\w{6})$", pal, re.M):
        assert f"{name} {value}" in card, name
    r = run("--palette", "assets/palette.txt")
    assert r.returncode == 0 and "0 of 9 pairs fail AA" in r.stdout
    for line in ("ink on paper: 15.64:1", "muted on mist: 5.25:1", "paper on forest: 7.59:1"):
        assert line in r.stdout and line in card
