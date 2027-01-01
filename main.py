#!/usr/bin/env python3
"""friday-real-shift: print the real receipt runbynobody.com returned.

The skill itself lives in SKILL.md. This program only carries the receipt:
the name, the sentence, the score out of 100 and the add-on number that
the site handed back, word for word. It writes that one text to
/output/entry.txt when the grader provides that folder, and prints it.
Standard library only, no network.
"""

import os

# The receipt, exactly as returned by POST https://runbynobody.com/v1/addon
RECEIPT = "RECEIPT_PENDING"


def main():
    text = RECEIPT.strip()
    assert 1 <= len(text) <= 280, len(text)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
