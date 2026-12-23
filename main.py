# SPDX-License-Identifier: MIT
"""Write a beginner Santal 33-inspired perfume recipe to entry.txt."""

import os

ENTRY = """Santal 33 at the Kitchen Table — 100 g batch

With a 0.01 g scale, glass beaker and dark spray bottle, weigh in, in order:
Perfumer's alcohol (95% ethanol) 78.0 g; ambroxan powder 2.5 g (stir till dissolved); sandalwood oil 8.0 g; cedarwood oil 4.0 g; leather accord oil 2.0 g; iris (orris) accord oil 2.0 g; cypriol oil for the dry papyrus note 1.5 g; cardamom oil 1.2 g; violet leaf absolute (10% dilution) 0.8 g. Total: 100.0 g.

Sandalwood leads, iris turns it powdery, leather, cedar and papyrus keep it dry, cardamom and violet lift the opening.

Stir 2 minutes, funnel into the bottle, cap tightly. Macerate 4 weeks in a cool, dark cupboard, shaking gently daily the first week, then weekly. Rest 48 hours after curing, then spray; it keeps softening for another month.

Safety: flammable — keep from flames, eyes and children. Patch-test one spray on your inner elbow and wait 24 hours before wearing; if redness, itching or burning appears, wash off and do not use on skin.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
