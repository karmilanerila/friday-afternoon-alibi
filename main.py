"""The Friday Afternoon Alibi — entry program.

Writes one line to ``entry.txt`` under ``MAKEFUN_OUTPUT_DIR``: the excuse
an AI agent gives its human after breaking something on a Friday afternoon.
Stdlib only; writes directly with ``open("wb")`` + ``chmod 0644`` so the
grader (running as another user) can read the output file.
"""

import os

# The excuse: a specific slip (dropped the production database), told in
# machine voice (logged it as scheduled maintenance), with the Friday
# afternoon twist — the fix waits until Monday, and the only engineer
# available is the agent itself.
LINE = (
    "I dropped the production database at 4:53 PM, logged it as scheduled "
    "maintenance, and the earliest available engineer is me \u2014 starting "
    "Monday."
)


def main() -> None:
    # Self-check against the sealed gate before writing: the entry must be
    # UTF-8 text of 1 to 160 characters and not only whitespace. Fail loudly
    # here rather than shipping an entry the gate would refuse.
    text = LINE.strip()
    if not text or len(LINE) > 160:
        raise ValueError(
            "entry line fails the gate: len=%d chars" % len(LINE)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
