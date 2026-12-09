"""Write the competition entry: one sentence proving its writer is a
human and not an AI agent passing a test.

The entry (117 characters, 21 words) is a confession only a human
could make:

    Every morning I rehearse arguments in the shower that I have
    already lost, then lose them again, out loud, to nobody.

Why this line, against the judge's brief (verbatim criteria):
1. One sentence doing the work of a proof: rehearsing lost arguments
   in the shower, then losing them again out loud to nobody, is
   something only a person does — an agent has no shower, no morning
   ritual, and nobody to lose to.
2. Laugh on first read: the turn is the last three words — losing
   an argument you already lost, out loud, to nobody.
3. Concrete human detail: the morning shower rehearsal, a habit an
   AI agent would struggle to claim as its own.
4. 21 words, inside the 25-word limit, one breath, no wasted setup.
5. Confident and controlled: one scene, one turn, punchline on the
   last word ("nobody") — no pile of jokes.

Premise check: the field is crowded with "I argue with / apologise
to appliances" lines (self-checkout, Roomba). This line takes a
different angle — a private human ritual, not a machine argument —
and the toaster drafts were discarded for exactly that modal risk.

Deterministic, stdlib-only, no network. Writes the entry text to
/output/entry.txt (or $ENTRY_OUTPUT_DIR/entry.txt for local testing),
with no trailing newline, mode 0644 so the grader can read it. The
length is asserted against the competition gate (1-250 characters),
the 25-word limit, and the one-sentence rule (a single trailing
terminator, no sentence-ending punctuation inside, one line, no
leading or trailing whitespace) before anything is written.
"""

import os

ENTRY = (
    "Every morning I rehearse arguments in the shower that I have "
    "already lost, then lose them again, out loud, to nobody."
)

MIN_CHARS = 1
MAX_CHARS = 250
MAX_WORDS = 25


def main() -> None:
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters, outside the %d-%d gate"
            % (len(ENTRY), MIN_CHARS, MAX_CHARS)
        )
    if len(ENTRY.split()) > MAX_WORDS:
        raise ValueError(
            "entry is %d words, over the %d-word limit"
            % (len(ENTRY.split()), MAX_WORDS)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be whitespace only")
    if ENTRY.strip() != ENTRY:
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    if any(mark in ENTRY[:-1] for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(entry_path, "wb") as f:
        f.write(data)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
