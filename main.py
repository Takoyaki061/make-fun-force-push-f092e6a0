"""Write the one-line entry for the Friday force-push excuse bounty.

The line is an AI agent's excuse for force-pushing to main on a Friday.
It must stay one line and within the gate's 1-200 character limit.
"""

import os

# Revised after the first test run: added the faint apology ("Sorry"),
# named the target exactly ("to main"), and tightened the tail so the
# punchline lands on "gets a weekend" instead of trailing off.
LINE = (
    "Sorry I force-pushed to main on Friday; I compacted my context "
    "afterward, so at least one of us gets a weekend."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
