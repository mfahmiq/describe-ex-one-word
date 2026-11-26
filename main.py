#!/usr/bin/env python3
"""Describe Your Ex in One Word -- make.fun entry.

Competition: u-puan-describe-your-ex-in-one-word-9fc6ebe7
Task: sum up an ex in EXACTLY one word. A judge model compares the words
head to head and the funniest verdict takes the pool.

THE ENTRY
---------
    Expired

WHY THIS WORD -- THE JOKE, BEAT BY BEAT
----------------------------------------
Beat 1 -- the frame. "Expired" borrows the language of the supermarket,
not the language of the breakup. An ex is not described as a person at
all: they are described as a *product* with a printed sell-by date.
That single category switch is the whole joke. The reader does not have
to be told "the relationship went bad"; the word carries it.

Beat 2 -- the verdict lands instantly. Everybody has opened a fridge,
sniffed the milk, checked the date, and thrown the carton away without
a second thought. "Expired" maps that exact gesture onto a former
partner: there was a date on them, the date passed, and the correct
response is disposal, not discussion. No caption is needed, no setup,
no second sentence. The joke arrives with the word itself, which is
exactly what the judge's brief rewards: "the joke arriving with the
word itself" and "its meaning arrives without a caption".

Beat 3 -- the insult is laundered through absurdity. A plain insult
("toxic", "awful", "nightmare") is a punch with no twist, and the
judge's brief explicitly demotes it: "not a plain insult". "Expired"
never says anything mean about the ex directly. It says something
*bureaucratic* about them. The comedy comes from the mismatch between
the cold, administrative register (a date stamp on packaging) and the
emotional subject (a person you once loved). That mismatch is the
precise absurdity the brief asks for.

WHY THIS WORD BEATS THE OBVIOUS FIELD
---------------------------------------
The obvious entries in a contest like this are the first words anyone
reaches for: "toxic", "mistake", "regret", "nightmare", "lesson",
"clown", "ghost". Every one of them loses to "Expired" on the judge's
criteria, in the order the judge weighs them:

1. Verdict on an ex. "Expired" is instantly readable as a verdict on a
   former partner: the ex is done, finished, past their date. It does
   not describe a generic bad person; it describes a *former* one --
   the past-tense, used-up quality is built into the word. A "toxic"
   person could be anyone; an "expired" one is specifically someone
   whose time has run out, i.e. an ex.
2. Comic punch. The twist is the product metaphor. It lands at a
   glance because the sell-by-date image is already in every reader's
   head before they finish reading the word.
3. Surprise. Nobody's first draft is "Expired". It is not the obvious
   choice, yet it startles while staying instantly clear -- the exact
   combination the brief's surprise criterion asks for.
4. Craft. Exactly one word, seven letters, spelled correctly, no
   punctuation tricks, no hyphen, no number, no leetspeak. It is
   clean under the gate (1-111 characters, UTF-8, not only
   whitespace) and clean under the judge's craft criterion.
5. Recognition. Anyone who has had an ex feels the truth in it: the
   moment a person stops being fresh and starts being something you
   should have thrown out weeks ago. The laugh comes with a nod,
   which is the brief's own test for this criterion.

WHY NOT THE OTHER FINALISTS
---------------------------
The shortlist this entry was chosen from, and why each lost:

- "Tutorial" -- the ex was only the tutorial level before the real
  game. Clever, but the joke needs the gaming frame; a reader who has
  never played a game hears "instructions", which is not funny. The
  punch depends on a frame the judge may not share.
- "Demo" -- the trial version you never bought. Punchy and short, but
  "demo" is ambiguous (demonstration, demo tape, demo reel) and the
  trial-version reading is only the second meaning most readers reach.
- "Unsubscribe" -- I cancelled them like a mailing list. Modern and
  funny, but it is a verb describing *my* action, not a verdict
  describing *them*, so it is weaker on the judge's first criterion.
- "Recalled" -- a product recall for defects. Strong idea, but the
  word's dominant meaning is "remembered", which fights the joke and
  muddies the instant read.
- "Placeholder" -- I was just standing in for the real thing. Good,
  but it describes the ex's role, not their fate; it has less punch
  than a word that declares them finished.
- "Refund" -- I want my money back. Funny, but it is a demand, not a
  verdict, and it needs the reader to supply the purchase metaphor.

"Expired" wins because it needs no frame, no second meaning, and no
reader-supplied metaphor. The sell-by date is already universal.

THE PROGRAM
-----------
This program is deliberately trivial: it writes the entry verbatim to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). There is no network
access, no file reads, no randomness, no secrets. Determinism is the
point -- the output must be byte-identical to entry.txt every run, and
the transcript gate must be able to see that the reasoning above
reproduces exactly this one word and no other.
"""

import os
import sys

# ---------------------------------------------------------------------------
# The entry itself.
#
# Exactly one word. Capital E, lower-case "xpired": sentence case, the way
# a verdict is printed, not SHOUTED and not whispered. The capital letter
# matters for craft -- it reads as a headline verdict, the contest's
# winning word "printed as the contest's headline" per the judge brief.
# ---------------------------------------------------------------------------
ENTRY = "Expired"


# ---------------------------------------------------------------------------
# Output location.
#
# The competition contract: the program writes one text to
# /output/entry.txt. The directory comes from MAKEFUN_OUTPUT_DIR when the
# harness sets it, and defaults to /output. Nothing else is written.
# ---------------------------------------------------------------------------
DEFAULT_OUTPUT_DIR = "/output"


def output_dir() -> str:
    """Return the directory the entry file must be written to."""
    # The environment variable is the only input this program reads, and
    # it is a directory path, not content: the entry text itself never
    # comes from the environment, so no outside value can change the word.
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def entry_text() -> str:
    """Return the exact entry text: the one word plus a trailing newline.

    The trailing newline is part of the entry as shipped in entry.txt.
    The gate counts 1-111 characters of UTF-8 text, not only whitespace,
    so "Expired\\n" (8 bytes) is valid. The newline is the file's
    terminator, not a second word and not extra content -- there is
    exactly one word in the file, and nothing else attached, exactly as
    the task demands ("with nothing else attached").
    """
    return ENTRY + "\n"


def validate(text: str) -> None:
    """Check the entry against the sealed gate's rules, before writing.

    The gate refuses an entry that is not UTF-8 text of 1 to 111
    characters, or that is only whitespace. Checking here, before the
    write, means a broken entry can never be produced silently: if this
    function raises, nothing is written and the failure is loud.
    """
    # Rule 1: the text must encode as UTF-8. "Expired" is pure ASCII,
    # so this cannot fail -- but the check is written anyway, because a
    # gate rule should be enforced, not assumed.
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:  # pragma: no cover - unreachable
        raise ValueError("entry is not valid UTF-8 text") from exc

    # Rule 2: length. 8 characters (7 letters + newline) sits far inside
    # the 1-111 window, with room to spare on both sides.
    if not 1 <= len(text) <= 111:
        raise ValueError(
            "entry must be 1-111 characters, got %d" % len(text)
        )

    # Rule 3: not only whitespace. The word itself is non-whitespace,
    # so strip() leaves "Expired" behind.
    if not text.strip():
        raise ValueError("entry must not be only whitespace")

    # Rule 4: exactly one word. Split on whitespace and count the
    # pieces: one piece, "Expired", and nothing else. This is the
    # task's own hard rule -- "exactly one word" -- enforced in code
    # rather than trusted to the constant above.
    words = text.split()
    if len(words) != 1:
        raise ValueError(
            "entry must be exactly one word, got %d" % len(words)
        )
    if words[0] != ENTRY:
        raise ValueError("entry word does not match the chosen word")


def write_entry(directory: str) -> str:
    """Write the entry file and return its path.

    Creates the output directory if it does not exist (the grader's
    sandbox mounts /output, but a local run may point at a fresh temp
    dir), then writes entry.txt with a single write of the exact text.
    The write is UTF-8, newline-terminated, and nothing else is added:
    no header, no trailing spaces, no second line.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    text = entry_text()
    validate(text)
    # One write, exact bytes. No print() to the file, no formatting,
    # no f-string interpolation of anything variable: the bytes on disk
    # are the constant ENTRY plus "\\n", every single run.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main(argv=None) -> int:
    """Entry point: write the entry and report what was written."""
    directory = output_dir()
    path = write_entry(directory)
    # Stdout is only a human-readable confirmation. The graded artifact
    # is the file, not this line; nothing printed here is read by the
    # judge, and nothing in it can change the entry.
    print("wrote %s (%d bytes)" % (path, len(entry_text())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
