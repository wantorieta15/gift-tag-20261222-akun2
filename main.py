"""The Strangest Gift Tag Under the Christmas Tree — entry generator.

Gate (checked in ``check`` before anything is written): the entry is
exactly one gift tag, 1-120 characters, a single line with no newline
or carriage return, valid UTF-8, and it must carry both halves of the
tag header — a ``To:`` recipient up front and a ``From:`` sender.

Output: ``entry.txt`` in ``MAKEFUN_OUTPUT_DIR`` when set, else
``/output``. The file is written directly with ``open()`` and then
chmodded 0o644 so the grader (a different uid) can always read it —
no tempfile + os.replace, which would leave the file at mode 0600.

The tag itself is built from short staccato beats: a plain To/From
header, a reveal that the gift is Gary, an escalation (the resignation
letter underneath him), and a final-clause punchline asking HR not to
shake the box.
"""

import os

ENTRY = (
    "To: HR. From: Secret Santa. It's Gary. "
    "So is the resignation under him. He wrapped both. "
    "Please don't shake Gary."
)


def check(text: str) -> str:
    """Validate the entry against the bounty gate and return it.

    Gate: 1-120 characters, one single line, a ``To:`` recipient at
    the start, a ``From:`` sender after it, and valid UTF-8.
    """
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.startswith("To:"):
        raise ValueError('entry must start with "To:"')
    if " From:" not in text:
        raise ValueError('entry must name a sender with "From:"')
    text.encode("utf-8")  # must be valid UTF-8
    return text


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    text = check(ENTRY)
    path = output_path()
    # Write straight to entry.txt (never tempfile + os.replace: that
    # leaves mode 0600 and the grader cannot read the file), then set
    # 0o644 explicitly so the result is world-readable.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(text)
    print(f"{len(text)} characters")


if __name__ == "__main__":
    main()
