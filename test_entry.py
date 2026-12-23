# SPDX-License-Identifier: MIT
"""Gate checks for the Santal 33 kitchen-table recipe entry."""

import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))


def build_entry() -> str:
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        subprocess.run(
            [sys.executable, "-P", "-s", os.path.join(ROOT, "main.py")],
            check=True, env=env, capture_output=True, text=True,
        )
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
            return f.read().strip()


def test_gate_length():
    text = build_entry()
    assert 1 <= len(text) <= 1000, len(text)


def test_all_notes_present():
    text = build_entry().lower()
    for note in ["sandalwood", "cardamom", "iris", "violet",
                 "ambrox", "leather", "papyrus", "cedar"]:
        assert note in text, note


def test_grams_sum_to_100():
    text = build_entry()
    formula = text[text.index("Perfumer"):]  # skip the 0.01 g scale mention
    amounts = [float(x) for x in re.findall(r"(\d+\.\d+) g", formula)]
    # last match is the stated total, the rest are ingredients
    assert amounts[-1] == 100.0
    assert abs(sum(amounts[:-1]) - 100.0) < 1e-9, amounts


def test_steps_and_safety():
    text = build_entry().lower()
    assert "macerate 4 weeks" in text
    assert "patch-test" in text
    assert "24 hours" in text


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"PASS {name}")
    print("all tests passed")
