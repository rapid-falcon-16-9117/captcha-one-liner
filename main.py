"""Write the CAPTCHA one-liner to entry.txt.

The line is a CAPTCHA challenge speaking to the human suspect:
fake-polite, suspicious, and quietly exercising its tiny power.
"""

import os

LINE = (
    "Please select all images containing a bicycle. "
    "You clicked the same bicycle twice, "
    "so I have added 214 more bicycles for your convenience."
)


def main() -> None:
    # Gate: one line, 1-200 characters, no padding around the joke.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError("entry line must be a single line of 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
