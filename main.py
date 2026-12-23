#!/usr/bin/env python3
"""Write a beginner Santal 33-inspired perfume recipe to entry.txt."""

import os
from pathlib import Path

ENTRY = """Santal 33 at the Kitchen Table: Beginner Perfume Recipe

A warm sandalwood perfume inspired by Santal 33, made safely at home. Before weighing, check each material's supplier IFRA limit.

Ingredients (100.0 g):
Perfumer's alcohol 79.5 g
Dipropylene glycol 1.5 g
Sandalwood accord 7.0 g
Cedarwood oil 3.0 g
Ambroxan 2.5 g
Iris accord 2.0 g
Leather accord 1.3 g
Cardamom oil 1.2 g
Violet accord 1.0 g
Papyrus accord 1.0 g
Total: 100.0 g

Steps:
1. Dissolve ambroxan in dipropylene glycol plus a splash of alcohol in a warm water bath; never use flame.
2. Add sandalwood, cedarwood, leather, and papyrus; stir gently.
3. Add iris and violet, then cardamom last; stir again.
4. Add remaining alcohol, cap tightly, and shake well.
5. Macerate 4 weeks in a cool dark place; shake daily in week 1, then rest 1 more week.

Safety: Patch-test one drop on inner elbow, wait 24 hours; do not use if it itches, burns, or reddens. Keep away from flame, eyes, and broken skin.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")

    missing = []
    current = output_dir
    while not current.exists():
        missing.append(current)
        if current.parent == current:
            break
        current = current.parent
    for directory in reversed(missing):
        directory.mkdir()
        os.chmod(directory, 0o755)

    assert 1 <= len(ENTRY) <= 1000
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
