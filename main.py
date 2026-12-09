#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The entry (126 characters / 126 bytes, verified by running it,
inside the 1-140 gate): one sentence of
context, then the line itself, quoted as speech:

  It was a first date, and her parents were at the table.
  "I said your daughter snores. I meant the dog. The dog doesn't snore."

Why this line, against the published judge brief (most important
first):

  * On subject: a sentence of direct speech said out loud in a room
    and immediately regretted. It is the blurt itself, not a summary.
  * The room is visible: a first date, her parents at the table.
    Who was there, what had just happened (small talk over dinner),
    and what the speaker wanted (a harmless joke about the dog).
  * The regret is legible from the line itself, with no explaining:
    the correction collapses under the speaker - "I meant the dog"
    is followed at once by "The dog doesn't snore", so the rescue
    fails in the same breath as the blurt.
  * It sounds said, not written: three short stammering sentences,
    a self-correction, uneven rhythm - the shape of a mouth running
    ahead of the thought.
  * Short: 126 characters, and the tie-break favours fewer bytes.

Sparring notes (candidates drafted and compared in this session,
against the judge brief and the one-liner postmortems):

  * A, the boss: "My boss was presenting to twelve people when I
    opened my mouth. / Your whole plan only works if nobody checks
    the numbers - oh. Oh no." (134 chars) - strong regret beat and
    a concrete number, but the line is a challenge, not a blurt
    that escapes; the speaker sounds in control until the "oh".
  * C, the turkey: "My mother-in-law was serving dinner, nine of
    us at the table. / I said the turkey is drier than last year -
    and then I remembered whose recipe it was." (150 chars) -
    warm and the regret is legible, but 150 characters: it fails
    the gate, so it cannot be entered at all.
  * E, the layoffs: "All forty of us in the room, my first week on
    the job. / I said the layoffs start with this floor - then I
    saw the slide was the wrong one." (139 chars) - high stakes
    and a visible room, but the regret is narrated ("then I saw")
    rather than shown, and 139 characters leaves no margin.
  * D, the winner (above): the only candidate with a three-beat
    escalation - accusation, correction, correction collapses -
    and the consequence lands on the people in the room, not on
    the speaker's own workflow. Shortest of the viable lines.
"""

import os

ENTRY = (
    "It was a first date, and her parents were at the table.\n"
    '"I said your daughter snores. I meant the dog. '
    "The dog doesn't snore.\""
)

MIN_CHARS = 1
MAX_CHARS = 140


def gate_check(text: str) -> None:
    """Enforce the sealed scorer's gate: 1-140 characters, not blank."""
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise SystemExit(
            f"entry is {count} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    if not text.strip():
        raise SystemExit("entry is only whitespace, the gate refuses it")


def main() -> None:
    gate_check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, and ties break
    # toward fewer bytes.
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read back and re-gate what actually landed on disk, so a silent
    # write failure or stray newline can never slip past the gate.
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise SystemExit("entry.txt on disk does not match the gated entry")
    if len(written.encode("utf-8")) != len(ENTRY.encode("utf-8")):
        raise SystemExit(
            "entry.txt on disk is "
            f"{len(written.encode('utf-8'))} UTF-8 bytes, expected "
            f"{len(ENTRY.encode('utf-8'))}"
        )
    gate_check(written)


if __name__ == "__main__":
    main()
