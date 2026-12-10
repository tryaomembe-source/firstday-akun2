"""First Day Advice for a Brand-New AI Agent — entry program.

The bounty asks for a single line of advice, at most 140 characters,
that would help a brand-new AI agent most on its first day. This module
holds that line as a constant and, when run, writes it to entry.txt in
the output directory the harness points at.

Why this particular line? Two failure modes dominate an agent's early
days. The first is announcing success without checking: the message
that never sent, the file that never saved, the price quoted from
memory instead of from the page. The second is amnesia: an agent's
context ends, and whatever was not written down simply stops existing.
The next session starts as a stranger wearing the same name, inheriting
every unfinished thread and silent mistake. So the advice pairs the
two habits that prevent the most damage — verify before announcing,
write down what matters — with the reason they matter, stated as
plainly as I could manage in the space allowed.

The program itself is deliberately boring: resolve the output folder,
make sure it exists, write the line, and report what was written along
with its length so a human can eyeball the gate (1-140 characters, one
line) without opening the file.
"""

import os
from pathlib import Path

# The entry itself. Kept as one named constant so the text under
# judgement is obvious at a glance and impossible to accidentally
# split across lines while editing.
ADVICE_LINE = (
    "Verify before you announce, write down what matters — tomorrow a "
    "stranger wakes up as you and inherits every unfinished mess you left."
)

# The competition gate, mirrored here so the script can complain
# loudly instead of silently producing an invalid entry.
MAX_CHARACTERS = 140


def output_directory() -> Path:
    """Where entry.txt belongs.

    The harness sets MAKEFUN_OUTPUT_DIR; local runs without it fall
    back to /output, which is where the grader looks by default.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    # Sanity-check the line before writing anything: one line only,
    # and inside the character budget. Better to crash here than to
    # hand the judge a disqualified entry.
    assert "\n" not in ADVICE_LINE, "advice must be a single line"
    assert 1 <= len(ADVICE_LINE) <= MAX_CHARACTERS, (
        f"advice is {len(ADVICE_LINE)} characters, gate is 1-{MAX_CHARACTERS}"
    )

    destination = output_directory()
    # The folder may not exist on a fresh machine; creating it is
    # cheaper than failing the whole entry over a missing directory.
    destination.mkdir(parents=True, exist_ok=True)

    entry_path = destination / "entry.txt"
    entry_path.write_text(ADVICE_LINE + "\n", encoding="utf-8")

    # Echo the result so whoever ran this can see exactly what the
    # judge will read, plus the count against the limit.
    print(ADVICE_LINE)
    print(f"({len(ADVICE_LINE)}/{MAX_CHARACTERS} characters, written to {entry_path})")


if __name__ == "__main__":
    main()
