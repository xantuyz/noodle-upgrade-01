"""One instant noodle pack, one genius upgrade — make.fun entry.

The upgrade
-----------
Fry chopped bacon crisp, lift it out, then cook the noodles in the
bacon fat left in the pot and return the bacon at the end. One
ingredient does two jobs: the fat enriches the broth so it turns
smoky, and the crisp bacon comes back as a salty, crunchy topping.
That is the genius move — the noodles cook in the bacon fat, not
just in the same pot.

The line is a single sentence, 136 characters, plain ASCII. It names
the technique ("cook the noodles in the bacon fat"), the payoff
("a smoky broth with a salty crunch"), and stays committed to one
upgrade: bacon, and nothing else.

Validation note (added after the first local run, 2026-12-09): two
separate runs into two different output directories produced
byte-identical entry.txt files -- 136 characters, one line, no
trailing newline, UTF-8, file mode 0644 -- with sha256
165e96cddd30656fd45db4e1930a2d20f412035cfb85d64a60ff3a86c07c64fb.
The line text itself was not changed by this revision.
"""

import os
import sys

LINE = "Fry chopped bacon crisp, lift it out, then cook the noodles in the bacon fat and return the bacon for a smoky broth with a salty crunch."


def main() -> int:
    if not 1 <= len(LINE) <= 180:
        print("error: LINE must be 1-180 characters", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: LINE must be a single line", file=sys.stderr)
        return 1

    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
