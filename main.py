"""Write one deadpan real-life error message to /output/entry.txt.

The joke is a loop every password resetter knows: after failing to
remember the old password, the system rejects the new one for matching
it. The error code is the punchline's accomplice, not decoration.
"""

import os

ENTRY = (
    "ERR_PASSWORD_REUSED: new password rejected for matching the "
    "password you spent 47 minutes failing to remember, Greg."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
