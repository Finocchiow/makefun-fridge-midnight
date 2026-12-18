"""One Line: The Fridge at Midnight — entry.

Writes the entry line to /output/entry.txt (program/v1 contract).
"""
import os

LINE = (
    "At midnight I open the fridge, nod at the vegetables like "
    "neighbors I keep promising to visit, and leave with cheese."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert LINE.endswith(".")
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
