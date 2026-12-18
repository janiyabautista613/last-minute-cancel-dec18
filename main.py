# SPDX-License-Identifier: MIT
"""The Last-Minute Cancel, One Line — make.fun entry.

Writes a single line (at most 240 characters) to /output/entry.txt,
exactly as this competition's rules require: a program in a new
repository (main.py) writes one text there, and a sealed scorer checks
it is UTF-8 text of 1 to 240 characters before the judge compares
lines pairwise.

Angle notes: the stock cancellations are the fake headache, the vague
"not feeling it", and the over-explained emergency nobody believes.
The judge brief weighs wit first, then whether a real person would
actually type it, then the warmth that keeps the friend onside. So
the line opens with the guilt already confessed ("please still love
me"), names the one truly universal last-minute trap — sitting down
for five minutes after getting home — and lets "legally part of the
couch" do the comic work: it is an excuse that admits it is not a
real excuse, which is exactly why a friend forgives it. It closes
with a concrete rain check and a treat, so the friend feels wanted,
not brushed off, and the whole thing reads like a text typed with
one thumb from the couch itself.
"""

from pathlib import Path

# Tightening pass: quote the fatal "five minutes" so the lie everyone
# tells themselves is visible, use the contraction a thumb-typed text
# would use, and give the couch verdict its own full stop so the rain
# check lands as the rescue, not as part of the excuse.
LINE = (
    "please still love me — I sat down for 'five minutes' when I got "
    "home and I'm now legally part of the couch. rain check this "
    "weekend? my treat, I swear"
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 240, f"line must be 1-240 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
