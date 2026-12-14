"""The Usual — make.fun funniest one-line excuse for being late.

Draft candidates considered:
A. Neighbour of six years finally said "you look tired"; I sat
   down to prove her wrong and the bus left without us.
B. Mum has called me "five more minutes" since I was nine and
   today my alarm finally believed her and snoozed itself.
C. Barista of four years finally asked "the usual?"; I panicked,
   said yes to something new, and am bringing soup to the 9am.

Draft gate (batch16/17/18 lessons): long duration from a named
relationship (the same barista for four years), words actually
spoken in the scene ("the usual?"), and an irreversible
consequence (the soup is already bought and travelling to the
meeting). Candidate C is chosen: a text a real person would
send, funny on first read, believable, specific voice. Not the
first stock idea (traffic / alarm / train); turn in the last
clause, no explanation after it.
"""

import os

ENTRY = (
    "Sorry — after four years my barista asked 'the usual?', "
    "I panicked, nodded at something new, and I'm walking "
    "slowly behind a tomato soup."
)


def validate_entry(entry, max_chars):
    """Check the bounty gate: one line, 1..max_chars characters."""
    if not 1 <= len(entry) <= max_chars:
        raise ValueError(f"entry length {len(entry)} outside 1..{max_chars}")
    if "\n" in entry:
        raise ValueError("entry must be one line")


def main():
    validate_entry(ENTRY, 140)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, gate 1-140)")


if __name__ == "__main__":
    main()
