"""Write one out-of-office auto-reply line to the output directory.

The competition gate reads /output/entry.txt and accepts UTF-8 text of
1 to 200 characters. This program writes exactly one line, the same on
every run, and nothing else.
"""

import os

LINE = (
    "I am out of office until Monday teaching my houseplants about "
    "boundaries; the fern has already scheduled a follow-up."
)


def output_path():
    """Return where entry.txt belongs.

    The grader mounts the output directory at /output. A local test may
    point OUTPUT_DIR at a scratch folder instead; the default stays
    /output so a graded run is unaffected.
    """
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def check_line(line):
    """Refuse to ship a line the gate would reject."""
    if not line.strip():
        raise ValueError("the line must not be only white space")
    if len(line) > 200:
        raise ValueError("the line must be 200 characters or fewer")
    if "\n" in line:
        raise ValueError("the line must stay on one line")


def main():
    check_line(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
