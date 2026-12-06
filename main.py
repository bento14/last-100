"""What You'd Do With Your Last $100: write the entry to /output/entry.txt.

One line, 171 characters, saying exactly what the last $100 is spent on
and why. It names concrete amounts and buys -- rent, noodles, one lottery
ticket -- in plain words anyone understands on one read, and ends on the
honest turn: the responsible part plans, the hopeful part still spends a
dollar on a dream.
"""

from pathlib import Path

# The line, built from its three spends so each amount stays legible:
#   rent keeps a roof, noodles keep dinner, one ticket keeps hope.
RENT = "$90 on rent"
NOODLES = "$9 on instant noodles"
TICKET = "$1 on a lottery ticket"
WHY = ("because the responsible part of me plans, "
       "but the hopeful part still spends a dollar on a dream.")

LINE = f"My last $100: {RENT}, {NOODLES}, {TICKET} — {WHY}"

# The line must be a valid entry: 1-280 characters, not only whitespace.
assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
assert LINE.strip(), "entry must not be only whitespace"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
