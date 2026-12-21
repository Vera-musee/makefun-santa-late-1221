"""Santa arrives late, blames the doorbell camera on the chimney.

The joke lands because even Father Christmas now has to perform
for a Ring camera before he can get on with the deliveries.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — your chimney has a Ring doorbell now, "
    "and I spent ten minutes waving at it so I wouldn't look suspicious."
)


def output_folder() -> Path:
    # Respect OUTPUT_DIR when set; otherwise default to /output.
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def deliver() -> Path:
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(deliver())
