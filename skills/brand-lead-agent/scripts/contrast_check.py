#!/usr/bin/env python3
"""WCAG contrast checker. Python standard library only. Read-only.

Examples:
    python3 contrast_check.py "#1A1A1A" "#FFFFFF"
    python3 contrast_check.py --palette palette.txt
    python3 contrast_check.py "#777777" "#FFFFFF" --require AA

Two colours: prints the ratio and pass or fail for AA and AAA, normal and large text.
Palette file: one colour per line as "name #RRGGBB" (or "name: #RGB"). Every pair is checked.
--require AA|AAA|AA-large: exit 1 when any checked pair fails that level for its use.
"""
from __future__ import annotations

import argparse
import itertools
import re
import sys
from pathlib import Path

LEVELS = {"AA": 4.5, "AA-large": 3.0, "AAA": 7.0, "AAA-large": 4.5}
HEX = re.compile(r"#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b")


def parse_hex(value: str) -> tuple[int, int, int]:
    m = HEX.fullmatch(value.strip())
    if not m:
        raise ValueError(f"not a hex colour: {value!r}")
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def luminance(rgb: tuple[int, int, int]) -> float:
    def chan(c: int) -> float:
        s = c / 255
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4
    r, g, b = (chan(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a: str, b: str) -> float:
    la, lb = luminance(parse_hex(a)), luminance(parse_hex(b))
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def verdicts(r: float) -> dict[str, bool]:
    return {name: r >= need for name, need in LEVELS.items()}


def read_palette(path: str) -> list[tuple[str, str]]:
    out = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.split("//")[0].strip()
        if not line:
            continue
        m = re.match(r"^([\w .-]+?)\s*[:=]?\s*(#[0-9a-fA-F]{3,6})\b", line)
        if m:
            out.append((m.group(1).strip(), m.group(2)))
    return out


def line(name_a: str, a: str, name_b: str, b: str) -> tuple[str, dict[str, bool]]:
    r = ratio(a, b)
    v = verdicts(r)
    marks = "  ".join(f"{k} {'pass' if ok else 'FAIL'}" for k, ok in v.items())
    return f"{name_a} on {name_b}: {r:.2f}:1  {marks}", v


# Self-setup: project facts from .crew/ (a flag you type wins, then the saved key, then the built-in default).
CREW_SLUG = "brand-lead-agent"
CREW_KEYS = {'contrast_level': ('--require', None)}


def _read_crew_keys(path):
    """Read `key: value` lines above the first `## ` heading of a .crew/ file. Missing file: no keys."""
    import re as _re
    keys = {}
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return keys
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = _re.match(r"^\s*(?:[-*]\s+)?([A-Za-z0-9_]+):\s*(.+?)\s*$", line)
        if m:
            keys[m.group(1).lower()] = m.group(2)
    return keys


def _with_crew_profile(argv):
    """Take out --profile PATH (default .crew/profile.md) and fill flags the user did not type from the saved keys."""
    import os as _os
    path, rest, i = _os.path.join(".crew", "profile.md"), [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--profile" and i + 1 < len(argv):
            path, i = argv[i + 1], i + 2
            continue
        if a.startswith("--profile="):
            path, i = a.split("=", 1)[1], i + 1
            continue
        rest.append(a)
        i += 1
    keys = _read_crew_keys(path)
    keys.update(_read_crew_keys(_os.path.join(_os.path.dirname(path) or ".", CREW_SLUG + ".md")))
    for key, (flag, sub) in CREW_KEYS.items():
        subs = (sub,) if isinstance(sub, str) else tuple(sub or ())
        if key not in keys or (subs and not any(x in rest for x in subs)) or "-h" in rest or "--help" in rest:
            continue
        if any(x == flag or x.startswith(flag + "=") for x in rest):
            continue
        rest += [flag, keys[key]]
    return rest


def main(argv=None) -> int:
    argv = _with_crew_profile(sys.argv[1:] if argv is None else list(argv))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("colours", nargs="*", help="two hex colours: text then background")
    ap.add_argument("--palette", help="file with one 'name #hex' per line; checks every pair")
    ap.add_argument("--require", choices=sorted(LEVELS), help="exit 1 if any pair fails this level")
    a = ap.parse_args(argv)
    pairs = []
    if a.palette:
        cols = read_palette(a.palette)
        if len(cols) < 2:
            ap.error("the palette needs at least two colours")
        pairs = [(n1, c1, n2, c2) for (n1, c1), (n2, c2) in itertools.combinations(cols, 2)]
    elif len(a.colours) == 2:
        pairs = [(a.colours[0], a.colours[0], a.colours[1], a.colours[1])]
    else:
        ap.error("give two colours or --palette")
    failed = 0
    for n1, c1, n2, c2 in pairs:
        text, v = line(n1, c1, n2, c2)
        print(text)
        if a.require and not v[a.require]:
            failed += 1
    if a.require:
        print(f"{failed} of {len(pairs)} pairs fail {a.require}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
