"""Write one deadpan real-life error message to /output/entry.txt.

The joke is a loop every password resetter knows: after failing to
remember the old password, the system rejects the new one for matching
it. The error code is the punchline's accomplice, not decoration.
"""

import os

# Bounty limits: one sentence, at most 25 words, 1-180 characters.
MAX_WORDS = 25
MAX_CHARS = 180

# The error code frames the joke as a system verdict; the detail
# lands the human failure (Greg) at the very end.
ERROR_CODE = "ERR_PASSWORD_REUSED"
ERROR_DETAIL = (
    "new password rejected for matching the "
    "password you spent 47 minutes failing to remember, Greg."
)

OUTPUT_PATH = "/output/entry.txt"


def render_entry() -> str:
    """Assemble the single-line error message from its two parts."""
    return f"{ERROR_CODE}: {ERROR_DETAIL}"


def validate_entry(entry: str) -> str:
    """Fail loudly rather than write an entry the grader would reject."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if len(entry.split()) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    return entry


def main() -> None:
    entry = validate_entry(render_entry())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
