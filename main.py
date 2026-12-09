# Friday 5 PM Hotfix — one sharp commit subject line.
#
# A commit subject has to name what broke and say it is fixed, in as few
# hard words as possible. The message is assembled from labelled parts so
# each part can be checked on its own, then the whole line is measured
# against the 100-character gate before it is written.

import os

GATE_CHARS = 100

PARTS = {
    "prefix": "fix:",
    "breakage": "Friday deploy swallowed login cookies;",
    "repair": "restored, redeployed, going home",
}

ORDER = ("prefix", "breakage", "repair")


def assemble(parts, order):
    chunks = []
    for key in order:
        piece = parts[key].strip()
        if piece:
            chunks.append(piece)
    return " ".join(chunks)


def sanity(line):
    complaints = []
    if not line.strip():
        complaints.append("empty line")
    if len(line) > GATE_CHARS:
        complaints.append("line is %d chars, gate is %d" % (len(line), GATE_CHARS))
    if "\n" in line or "\r" in line:
        complaints.append("commit subject must be one line")
    if "!" in line:
        complaints.append("no exclamation marks allowed")
    return complaints


def run():
    line = assemble(PARTS, ORDER)
    for complaint in sanity(line):
        raise SystemExit("invalid commit line: " + complaint)

    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(destination, 0o644)
    print("wrote %s (%d chars)" % (destination, len(line)))


run()
