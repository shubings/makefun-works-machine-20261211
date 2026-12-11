"""It Works on My Machine entry writer (make.fun).

Competition slug: u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016

Instead of the bare excuse, the entry confesses exactly why it works
here and nowhere else: the .env file from March that was deleted from
the repo, the cache from Tuesday, and a timezone that does not
exist. Specificity is the joke.

Running this file writes entry.txt into $MAKEFUN_OUTPUT_DIR when set,
otherwise /output, otherwise the current directory.
"""

import os
from pathlib import Path

ENTRY = (
    "It works on my machine — because my machine still has the .env "
    "file from March that I deleted from the repo, the cache from "
    "Tuesday, and a timezone that doesn't exist.\n"
)


def target_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    directory = target_directory()
    try:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
