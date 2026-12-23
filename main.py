"""Two Bowls: one unsent text message, written to the output directory.

The whole entry is a single sentence: the message its maker wishes
they had sent to someone and never did. It stands alone, in the
natural voice of a real text, with no explanation around it.
"""

import os
import shutil

MESSAGE = (
    "mom, I finally made your chicken soup right tonight "
    "and set out two bowls before I remembered"
)


def main() -> None:
    """Write the one-sentence entry to entry.txt in the output dir."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear stale files from earlier runs, but never remove the
    # output directory itself: on the grader it is a mount point.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
