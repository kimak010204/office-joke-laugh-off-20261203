"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

Deterministic: no network, no clock, no randomness. Two runs produce
byte-identical output.
"""

import os

JOKE = (
    "My manager announced unlimited PTO, then took a week off and came "
    "back with a tan and a spreadsheet tracking who else dared to try."
)


def main() -> None:
    # Gate check, same rules the scorer applies: 1-200 chars, one line.
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert "\n" not in JOKE and JOKE.strip(), "joke must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
