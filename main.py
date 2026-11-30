"""The Funniest Deadline Excuse.

Writes one funny excuse for missing a deadline to
/output/entry.txt. Pure stdlib only (os, sys).
"""

import os
import sys

LINE = "My dog ate my deadline, then the backup, then my charger \u2014 he's a very thorough project manager."
# The punchline lands on the last words: "a very thorough project
# manager" — the dog is promoted from saboteur to middle management.
# The setup escalates through three concrete casualties (the deadline
# itself, the backup, the charger), so each beat is more absurd than
# the last, and the twist reframes the whole disaster as competent
# project management. At 96 characters the line stays well under the
# 120-char gate, and it sounds like something a real person would
# actually say out loud to their boss.

MAX_CHARS = 120


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Self-check gate: 1-120 chars, single line, not whitespace-only.
    if not LINE or not LINE.strip():
        print("gate failed: line is empty or whitespace-only", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print("gate failed: line is %d chars, over %d" % (len(LINE), MAX_CHARS),
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("gate failed: line is not a single line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave the file readable.
    # chmod the file only, never the output directory (that breaks the grader).
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

    # Read-back verification: byte-exact, valid UTF-8, no trailing newline.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != LINE.encode("utf-8"):
        print("verification failed: file bytes differ", file=sys.stderr)
        return 1
    text = raw.decode("utf-8")
    if len(text) != len(LINE) or "\n" in text:
        print("verification failed: length or line check", file=sys.stderr)
        return 1
    if text.strip() != LINE or text != text.strip():
        print("verification failed: unexpected surrounding whitespace", file=sys.stderr)
        return 1

    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
