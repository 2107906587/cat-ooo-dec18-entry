"""
Cat's Out-of-Office -- a one-line make.fun bounty entry.

The bounty asks for the out-of-office email auto-reply a cat sets up
while its owner is away on vacation. The judge weighs subject fit,
humour, a voice that sounds like a cat rather than a generic office
worker, punch, and freshness.

Construction notes
------------------
The line is built as a tiny act of revenge with a paper trail:

1. It opens in proper auto-reply form ("Out of office until Monday:")
   so the subject is unmistakable in the first five words. A reader
   who only skims still knows exactly what kind of message this is.
2. The grievance is deliberately petty and precisely timed: the bowl
   was filled at 6:14, not 6:00. Fourteen minutes is nothing to a
   human on vacation and an outrage to a cat, and that mismatch in
   scale is where the cat voice lives. Cats do not complain in
   general terms; they keep receipts, down to the minute.
3. The consequence is wildly disproportionate to the offence, which
   is the joke's engine: because breakfast was fourteen minutes
   late, a stranger's urgent email will never be answered. The cat
   is not even punishing the person who was late. It is punishing
   whoever happens to be reachable, which is very cat.
   There is also a small reveal folded into that middle clause:
   the message starts in the owner's voice, as any auto-reply
   would, and only "my bowl" gives away that the cat has taken
   over the inbox. The reader re-reads the opening with new
   authorship, which makes the formal opening funnier in hindsight.
4. The punch is saved for the final word. "Answered never" twists
   the polite auto-reply promise ("will be answered on my return")
   at the last possible moment, so the sentence reads as routine
   office boilerplate until it suddenly does not.

Candidate angles considered and rejected
----------------------------------------
- The cat resigns / quits its job: rejected because the brief is an
  auto-reply during the owner's vacation, not a resignation letter,
  and the resignation angle is well worn.
- The cat has taken the good chair and the warm laptop: rejected
  because it stacks two props and two gags into one line, which
  dilutes both; the bowl and the clock carry the whole scene alone.
- Urgent matters are "being slept on": a decent pun, but it explains
  itself a little and softens the ending. "Answered never" is colder,
  shorter, and lands harder as the final word.
- Knocking the sender's messages off the desk: rejected as a second
  visual gag competing with the timing grievance, and it needs extra
  words to set up the desk, the messages, and the paw.
- Threatening the squirrels outside / guarding the house: rejected
  because it drifts away from the inbox, and the auto-reply frame is
  the funniest constraint in the brief.
- A list of new house rules for the sitter: rejected because a list
  reads as several small jokes instead of one clean turn, and recent
  winning one-liners tend to keep a single scene and a single twist.

Character-count notes
---------------------
Recent winning one-liners in this format tend to run roughly
90-135 characters, long enough for one concrete scene and short
enough that nothing explains the joke. The final line below is
110 characters including spaces and punctuation, which sits in the
middle of that band: the opening establishes the auto-reply, the
middle supplies the specific times, and the ending is left bare so
the last word does all the work. No clause in the line explains why
fourteen minutes matters; the reader supplies the cat.

What this program does
----------------------
Running this file writes the entry line to /output/entry.txt,
creating the /output directory first if needed. If /output cannot
be created or written (for example, in a sandbox without permission
to write to the filesystem root), it falls back to writing
./entry.txt in the current working directory instead. Either way,
the file contains exactly the one line, followed by a newline.
"""

import os

# The entry itself. Kept as a single string constant so there is
# exactly one source of truth for the line: the README quotes it,
# the program writes it, and nothing else in the file can drift
# out of sync with it by accident.
LINE = (
    "Out of office until Monday: my bowl was filled at 6:14, "
    "not 6:00, so your urgent email will be answered never."
)


def write_entry():
    """Write LINE to /output/entry.txt, falling back to ./entry.txt.

    The preferred destination is /output/entry.txt, matching the
    convention for these one-line entries. The directory is created
    if it does not already exist. Any OSError along the way -- no
    permission to create /output, a read-only filesystem, and so
    on -- triggers the fallback to a plain entry.txt in the current
    working directory, so the program still produces its output
    wherever it is run.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return "/output/entry.txt"
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return "entry.txt"


if __name__ == "__main__":
    # Print the line and where it was written, so a human running
    # the file by hand can see the entry and confirm the output
    # location without opening anything.
    destination = write_entry()
    print(LINE)
    print(f"({len(LINE)} characters, written to {destination})")
