"""One percent battery: one last line.

Angles drafted:
1. Tell my charger I loved her and delete my screenshots.
2. If this is my last percent, I regret every group chat.
3. Do not let me die on a software update, I beg you.
4. One percent left: finally, an excuse to stop replying.
5. Bury me with the good cable, not the frayed one.

Winner: angles 1 and 3 combined. The charger farewell is tender,
the screenshots are the panic, and the software update is the
punchline everyone has lived.
"""

import os
from pathlib import Path

# Revised: "do not" spelled out reads like a dying wish delivered
# slowly; the contraction rushed the final beat.
ENTRY = "Tell my charger I loved her, delete my screenshots, and whatever you do, do not let me die on a software update."


def main() -> None:
    assert len(ENTRY) < 160, "entry must be under 160 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
