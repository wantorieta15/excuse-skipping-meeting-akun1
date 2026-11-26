#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting - Akun 1 (@walta-exchange).

Writes one razor-sharp, single-line excuse (<= 200 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Formula, learned from Make Fun text-bounty winners (Laugh Sprint,
Zero Use): first-person voice, one concrete specific scene, punchline
in the last words. The judge rewards: on-topic excuse, sharp
surprising turn, true to office life, one tight line, fresh angle
(no stock wifi / cat / dentist excuse).
"""

import os

ENTRY = (
    "I won't be there \u2014 I finally read the invite and it says "
    "'no agenda', which is just a nap with witnesses."
)


def build_entry() -> str:
    """Return the final entry text (single line, 1-200 chars)."""
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = build_entry()
    # Direct write (no mkstemp / NamedTemporaryFile + os.replace):
    # atomic-write leaves the file mode 0600 and the grader cannot read it.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
