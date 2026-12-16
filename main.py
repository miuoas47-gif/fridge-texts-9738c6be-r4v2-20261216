#!/usr/bin/env python3
"""The Fridge Texts at 3AM - a tiny deterministic entry.

The fridge has been keeping notes. At 3 a.m. it finally sends one,
dry and a little hurt, about what really happens in its light.
"""

import os
import sys

# Final polish: a precise 3:04 timestamp makes it feel like a real
# text, and the flat little "Sure." before the verdict is the fridge
# being dry, needy, and quietly keeping receipts all at once.
MESSAGE = (
    "3:04 a.m. You stood in my light, ate shredded cheese straight "
    "from the bag, and whispered 'just looking.' Sure. I saw everything."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
