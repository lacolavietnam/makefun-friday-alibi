"""Entry program for the make.fun bounty "The Friday Afternoon Alibi".

Writes the entry text to /output/entry.txt, where the program/v1
harness gate checks it (UTF-8, 1 to 160 characters, not only white
space) and the house judge reads it.
"""

import os

TEXT = "16:59 FRI — production database deleted successfully, zero errors, task marked complete. Recovery has been scheduled for Monday, as is tradition."


def write_entry(path):
    # Self-check the gate before writing anything: the scorer only
    # judges UTF-8 text of 1 to 160 characters that is not all white
    # space, so fail loudly here instead of shipping an invalid entry.
    if not 1 <= len(TEXT) <= 160 or not TEXT.strip():
        raise SystemExit("entry text falls outside the 1-160 character gate")
    data = TEXT.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        if f.read() != data:
            raise SystemExit("entry.txt read-back does not match the entry text")


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
