"""Entry for make.fun bounty "Apakah semua air sama?".

The program writes a single one-line answer to /output/entry.txt.
The competition gate accepts UTF-8 text of 1 to 140 characters that
is not only white space, so the line is checked against that gate
before anything is written. The output is a fixed string: no clock,
no randomness, no network, standard library only.
"""

from pathlib import Path

# The one-line answer: not all water is the same, because although
# the formula never changes, each drop carries a different history.
ANSWER = (
    "Tidak: rumusnya sama-sama H2O, tapi biografinya beda \u2014 "
    "ada yang turun dari awan, ada yang baru keluar dari cucian piring."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

MIN_CHARS = 1
MAX_CHARS = 140


def check_gate(text):
    """Return the text unchanged if it passes the competition gate.

    The gate wants 1 to 140 characters of UTF-8 text that is not
    only white space, on a single line. Anything else is a bug in
    this entry, so it raises instead of writing a doomed file.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("answer must stay on one line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "answer length %d outside %d..%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("answer must not be only white space")
    text.encode("utf-8")
    return text


def main():
    line = check_gate(ANSWER)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
