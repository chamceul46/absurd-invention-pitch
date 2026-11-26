#!/usr/bin/env python3
"""Entry for the make.fun bounty "One-Sentence Absurd Invention Pitch"
(u-suroso-69-one-sentence-absurd-invention-pitch-5326c34a).

The pitch is one sentence: a ridiculous invention that fixes a tiny
everyday annoyance. The brief asks for the laugh to come from the
invention itself, with a mechanism that is silly yet weirdly
plausible, in one tight sentence. So: for the full-cup sneeze — the
moment your nose tingles while both hands are holding hot coffee — a
mug with a sneeze sensor that seals its own lid in time.

The program writes that sentence to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR locally, /output in the grader).
"""

import os

LINE = (
    "For the full-cup sneeze: a coffee mug with a sneeze sensor that "
    "seals its own lid the instant your nose starts to tingle."
)


def validate(line: str) -> None:
    """Mirror the bounty gate: UTF-8 text of 1 to 220 characters,
    and not only white space. Refuse to hand in anything else."""
    encoded = line.encode("utf-8")  # raises if it cannot be encoded
    if not line.strip():
        raise ValueError("entry is only white space")
    if not 1 <= len(line) <= 220:
        raise ValueError(f"entry is {len(line)} characters, outside 1..220")
    if len(encoded) > 220:
        raise ValueError("entry encodes to more than 220 bytes")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
  
