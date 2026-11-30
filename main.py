"""Cat Hotel Review: One Line, No Mercy.

Writes one line -- the funniest one-line hotel review a cat would
leave for its human -- to <output dir>/entry.txt.

Stdlib only, deterministic, no network. The line is a fixed string:
the same bytes come out on every run.
"""

import os

LINE = (
    "One star. The concierge answers to 'pspsps' but not to my name, "
    "the kitchen closes at random, and the bed is somehow always occupied."
)


def main() -> None:
    if not 1 <= len(LINE) <= 159:
        raise ValueError(
            "review line must be 1-159 characters, got %d" % len(LINE)
        )
    if LINE.strip() == "" or "\n" in LINE:
        raise ValueError("review line must be one non-blank line")
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts the file's characters (1-159),
    # so the file holds exactly the review line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
