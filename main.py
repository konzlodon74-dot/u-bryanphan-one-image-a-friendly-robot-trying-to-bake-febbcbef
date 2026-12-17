#!/usr/bin/env python3
"""Copy the bundled entry.png to the output location.

The picture shows a tiny kitchen robot, dusted in flour and wearing
a little apron, proudly holding a hilariously lopsided sourdough
loaf above its head with both arms. Warm morning light, one clear
comic idea: the loaf is far too big and crooked, and the robot
could not be prouder of it.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    destination = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
