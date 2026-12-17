"""Delete Prod, Say Please one-liner entry.

The most polite note an agent could leave after wiping production:
a respectful send-off into the void, signed with kind regards.
"""

import os

LINE = (
    "I respectfully sent the production database into the void, "
    "then signed off: Kind regards, so sorry."
)


LIMIT = 200


def check(line):
    # Gate is 1-200 UTF-8 characters, not only whitespace; the judge reads
    # one line, so refuse anything blank, multi-line or over the cap rather
    # than writing an entry that scores zero. The apology as shipped is 99
    # characters, polite sign-off included.
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("apology must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"apology is {len(line)} chars, over {LIMIT}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
