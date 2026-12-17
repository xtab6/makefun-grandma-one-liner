"""Grandma's Funniest One-Liner: write exactly one line to /output/entry.txt."""

import os
import shutil
from pathlib import Path

# One line, grandma's voice: she has already told your aunt you are
# bringing dessert, so her little social lie now has to be fed, and
# only a homemade one will survive the aunt's inspection. Setup-free,
# guilt with a concrete obligation, and the turn lands on the final word.
LINE = (
    "I told your aunt you're bringing dessert Sunday, dear. "
    "You weren't, but now the lie needs a homemade pie."
)


def output_dir() -> Path:
    grader_out = Path("/output")
    if grader_out.is_dir():
        return grader_out
    local_out = Path(os.environ.get("ENTRY_OUTPUT_DIR", "output"))
    local_out.mkdir(parents=True, exist_ok=True)
    return local_out


def main() -> None:
    out = output_dir()
    # Clean only the contents of the output folder, never the folder itself:
    # the grader mounts it, and removing it fails.
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    text = LINE.strip()
    assert "\n" not in text and "\r" not in text
    assert 1 <= len(text.encode("utf-8")) <= 120
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
