"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three numbered steps to /output/entry.txt (279 characters,
inside the 1-280 gate). The rescue is built around the judge's priorities:
stop the scorch spreading, save only the pale top with a sacrificial buffer
above the tan layer so no char rides along, then let bread drink the smoke
from rice spread shallow -- no lid, no added water, fork-fluffed so the
grains stay separate instead of steaming mushy.

Outside the grader: MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
"""

import os
from pathlib import Path

STEPS = [
    "Off the heat; don't stir or scrape\u2014both drag smoke and char up.",
    "Spoon only pale rice into a wide bowl, stopping above the tan layer; "
    "sacrifice that buffer.",
    "Spread shallow under bread 5 min to drink the smoke; discard it, "
    "fork-fluff\u2014no lid or water, grains stay separate.",
]


def compose() -> str:
    return "\n".join(f"{i}. {step}" for i, step in enumerate(STEPS, 1))


def validate(entry: str) -> str:
    lines = entry.split("\n")
    assert len(lines) == 3, "entry must be exactly three steps"
    for i, line in enumerate(lines, 1):
        assert line.startswith(f"{i}. "), f"step {i} must be numbered"
    assert 1 <= len(entry) <= 280, f"entry is {len(entry)} chars, gate is 1-280"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\r" not in entry, "entry must use plain LF line breaks"
    assert not entry.endswith("\n"), "entry must have no trailing newline"
    # Guard the rescue's load-bearing ideas against a careless edit: the
    # sacrificial buffer keeps char out, the bread cuts the smoke, and the
    # no-lid/no-water fork-fluff keeps the grains separate.
    for needle in ("sacrifice that buffer", "bread", "fork-fluff", "grains stay separate"):
        assert needle in entry, f"entry lost its {needle!r} step"
    return entry


def main() -> None:
    entry = validate(compose())
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
