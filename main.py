"""The Hinges Voted No: one sentence, the umbrella's own excuse.

Writes one sentence to /output/entry.txt for make.fun's "Your
Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse"
bounty. The umbrella pleads its record (a hundred drizzles
survived), names the exact scene (a sideways gust outside the
sister's wedding), and shifts the blame to the owner who left its
hinges rusting all winter, so the vote at the end sounds almost
reasonable. It is a fixed string written for this bounty: no
network, no clock, no randomness, no input, so every run is
byte-identical.

Usage: python3 main.py (writes /output/entry.txt)
   or  python3 main.py <outdir> for a local check.
"""

import os
import sys

# Three beats in 149 characters: the hundred-drizzle record, the
# sideways gust at a named family wedding, and the rusted hinges
# voting no -- the owner's neglect makes the surrender sound
# almost reasonable, and the punch word "no" stays last.
LINE = (
    "A hundred drizzles I survived, but you opened me into a "
    "sideways gust outside your sister's wedding, and hinges "
    "you left rusting all winter voted no."
)
LIMIT = 200  # sealed gate: 1 to 200 UTF-8 characters in entry.txt


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    if not LINE.strip() or "\n" in LINE or len(LINE) > LIMIT:
        print("error: line must be one non-empty line within the limit",
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
