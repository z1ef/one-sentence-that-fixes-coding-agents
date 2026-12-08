#!/usr/bin/env python3
"""One sentence that fixes coding agents — make.fun bounty
u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b

Writes one sentence (max 200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt ("/output" in the grader's container).
Deterministic: fixed string only — no input, no network, no randomness,
no model call.

Why this line, in three beats:
  1. Concrete failure — a coding agent calling a function it never saw
     in this repo: the hallucinated-API failure mode, the one that
     silently ships code that cannot run.
  2. Second beat — open the real source and paste the exact signature
     found: a checkable action, not advice, precise enough to paste
     into CLAUDE.md unchanged.
  3. Punchline — if you cannot find it, say so instead of inventing
     one: the loop closes on admission, so the agent cannot paper over
     the gap with a confident guess.
"""

import os
import stat
import sys

LINE = (
    "Before calling any function you did not see in this repo, open its "
    "real source, paste the exact signature you found, and if you cannot "
    "find it, say so instead of inventing one."
)

# Runtime gate, mirroring the bounty: one sentence, UTF-8 text of 1 to 200
# characters, not only white space. Refuse to write anything invalid
# rather than hand the judge a dead entry.
length = len(LINE)
if length < 1 or length > 200 or not LINE.strip():
    print(f"entry line is {length} characters; gate needs 1-200", file=sys.stderr)
    sys.exit(1)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
# The grader reads outputs as another user: leave the file world-readable.
os.chmod(path, 0o644)
