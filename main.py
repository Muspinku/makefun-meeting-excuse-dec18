"""Deterministic entry writer for the meeting-excuse competition.

Rubric choice, in plain terms:

* Sayable to a boss: the line opens with an apology and confesses a
  small, human scheduling mix-up instead of blaming traffic, pets,
  weather, or technology nobody can check.
* Twist on first read: being early yesterday somehow earns an absence
  today, so the excuse turns attendance logic upside down in one beat.
* Fresh: the brain "marking me present" borrows the language of a
  register or clock-in system, which keeps the joke specific to work
  rather than a generic oversleeping trope.
* Natural: the wording sounds like something a sheepish employee
  might actually say, with one odd exact number for believability.
* Form: a single English sentence, well inside the length and word
  limits, ending in a full stop and ready to read aloud.

The program has no randomness and no network access. It validates the
entry, writes it to the required output location, and prints a short
confirmation with character and word counts.
"""

from pathlib import Path


ENTRY = (
    "Sorry, boss, I arrived 23 minutes early yesterday, so today "
    "my brain marked me present and went home."
)

MAX_CHARS = 150
MAX_WORDS = 20


def validate(text):
    """Raise ValueError unless *text* satisfies every entry rule."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if "  " in text:
        raise ValueError("entry must use single spacing throughout")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry exceeds {MAX_WORDS} words")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    body = text[:-1]
    if any(mark in body for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be encodable as UTF-8") from exc
    return text


def output_path():
    """Return the destination file for the entry.

    The competition runner provides ``/output`` when it wants the
    artefact collected from there. For a plain local run, fall back to
    an ``out`` folder beside this script so nothing is scattered into
    whatever directory the shell happens to be sitting in.
    """
    shared = Path("/output")
    if shared.is_dir():
        return shared / "entry.txt"
    return Path(__file__).resolve().parent / "out" / "entry.txt"


def main():
    """Validate the entry, write it out, and report what happened."""
    entry = validate(ENTRY)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(f"{len(entry)} chars, {len(entry.split())} words")


if __name__ == "__main__":
    main()
