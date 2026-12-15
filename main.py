"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short funny line to /output/entry.txt: the text an alarm
clock sends its owner at 5 A.M. The line was picked from the three
candidates in candidates.md. Variant B won because the alarm gets a
motive of its own -- a hired betrayer loyal to yesterday-you, who
tipped better -- so the joke is on-theme, avoids snooze-button
material, and saves its punch for the final words.

The program is deterministic: every run writes exactly the same
line, with no randomness, no clock reads and no network access.
"""

import os

# The chosen line. Keep it a single sentence ending with a period,
# inside the 1-140 character gate, with the punch at the very end.
ENTRY_LINE = (
    "Yesterday-you paid me to betray today-you at 5 a.m., "
    "and frankly, yesterday-you tipped better."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_line(line):
    """Fail loudly if the line ever drifts outside the gate."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not line.endswith("."):
        raise ValueError("entry line must end with a period")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry line must be 1-140 characters")
    # Theme guard: the judge's first test is that this is plainly a
    # 5 A.M. alarm text, so refuse to ship a line that drops the time.
    if "5 a.m." not in line:
        raise ValueError("entry line must mention 5 a.m.")
    return line


def main():
    line = check_line(ENTRY_LINE)
    # Create the output directory if needed. Never remove or chmod
    # /output itself: in the grader it is a mount owned by someone
    # else, and touching the directory would fail the run.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
