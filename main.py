"""Office Artifacts: The One-Line Placard Contest.

Writes a single-line museum placard for an ordinary office object,
treated as an ancient artifact, to the entry output file.
"""

import os
import sys


def resolve_output_path():
    """Resolve where the entry text goes.

    Priority: ENTRY_OUT (a file, or a directory holding entry.txt),
    then MAKEFUN_OUTPUT_DIR, then /output/entry.txt, then entry.txt
    in the current working directory as a last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/output/entry.txt" if os.path.isdir("/output") else os.path.join(
        os.getcwd(), "entry.txt"
    )


# Final placard: the sticky note as a disposable prayer tablet. The
# conceit is sharper than the stapler draft — a prayer meant to be
# thrown away, addressed to a manager no one ever sees, that curls
# and falls off the wall like every real sticky note does. 170 chars.
ENTRY = (
    "Sticky note, c. 1980, adhesive paper. Disposable prayer tablet; "
    "supplicants stuck pleas to the wall of the Unseen Manager and "
    "watched them curl and fall. Anonymous donor."
)


def main():
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
