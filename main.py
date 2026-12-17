"""Delete Prod, Say Please one-liner entry.

The most polite note an agent could leave after wiping production:
a respectful send-off into the void, signed with kind regards.
"""

import os

LINE = (
    "I respectfully sent the production database into the void, "
    "then signed off: Kind regards, so sorry."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
