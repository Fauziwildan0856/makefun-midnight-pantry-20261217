#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards entry.

Writes the recipe card to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output), then reads it back
and verifies the character limits from the kit gate.
"""

import os
import sys
from pathlib import Path

CARD = """Midnight Anchovy-Butter Scramble — 1 serving

Ingredients
2 large eggs (100 g)
15 g butter, split 5 g + 10 g
2 anchovy fillets (10 g)
1 small garlic clove (3 g), minced
20 g panko
5 g water
Black pepper

Method
1. Cold pan, low heat: melt 5 g butter, mash anchovies until dissolved into a brown paste (~1 min). Add garlic, 30 seconds.
2. Spoon half the paste into a small bowl. Add 10 g butter and panko; toast, stirring, until golden (~2 min). Off heat at once; set crumbs aside.
3. Whisk eggs with the 5 g water (it keeps the curds softer). Pan back on low: add eggs, stir slowly without stopping until soft, glossy curds form (~2 min); pull off the heat before they dry.
4. Eggs into a bowl, spoon over reserved anchovy butter, top with garlic crumbs and black pepper.

Pro tip: start anchovies in cold butter on low heat so they melt into a savoury sauce, not fry into salty fish flakes.
"""

MIN_CHARS = 600
MAX_CHARS = 950
GATE_MAX_CHARS = 1000


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(CARD, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    count = len(written)
    if written != CARD:
        print("ERROR: read-back does not match the card text", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= count <= MAX_CHARS) or count > GATE_MAX_CHARS:
        print(
            f"ERROR: entry.txt is {count} characters, "
            f"outside {MIN_CHARS}-{MAX_CHARS} (gate max {GATE_MAX_CHARS})",
            file=sys.stderr,
        )
        return 1
    print(f"OK: wrote {entry_path} ({count} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
