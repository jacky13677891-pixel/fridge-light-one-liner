"""Write the Fridge Light Saw Everything at 3 A.M. entry to /output/entry.txt."""
import os

# The line is built from short pieces so the file stays easy to read.
PARTS = [
    "At 3 a.m. I lit you eating the lasagna",
    "you saved for lunch \u2014 \u2018just a safety taste,\u2019",
    "you\u2019ll blame your brother at breakfast;",
    "your brother was asleep, I was not.",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 160, "entry must be 1 to 160 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
