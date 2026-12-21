"""Deterministic entry writer for the meeting-excuse competition.

Why this line, in plain terms:

* Sayable to a boss: it opens with an apology and confesses a small,
  checkable habit -- writing the time on a hand -- instead of blaming
  traffic, pets, weather, or technology nobody can verify.
* A physical chain: hand, surgeon-grade wash, scrubbed clean. Each
  beat is an action a listener can picture, so the joke builds in
  the body rather than in an abstract personification.
* Twist with a price: the exact 9:30 does not just vanish, it comes
  clean off a whole career. The last word raises the stakes from a
  missed meeting to a sheepish employee scrubbing away his future.
* Fresh collision: handwriting, surgical hygiene, and office
  attendance are three different worlds colliding in one sentence,
  which keeps it clear of stock oversleeping and alarm tropes.
* Form: a single English sentence of 97 characters and 19 words,
  inside the 150-character and 20-word limits, ending in a full
  stop and ready to read aloud exactly as written.

The program has no randomness and no network access. It validates
the entry against every rule, writes it to the required output
location, and prints a short confirmation with the counts.
"""

from pathlib import Path


ENTRY = (
    "Sorry, boss, I wrote it on my hand, washed like a surgeon, "
    "and scrubbed 9:30 clean off my career."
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
    artefact collected from there. For a plain local run, fall back
    to an ``out`` folder beside this script so nothing is scattered
    into whatever directory the shell happens to be sitting in.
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
    # The runner collects /output as a different user, so leave the
    # artefact readable by everyone rather than owner-only.
    destination.chmod(0o644)
    print(entry)
    print(f"{len(entry)} chars, {len(entry.split())} words")


if __name__ == "__main__":
    main()
