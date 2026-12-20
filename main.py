"""Write the one-line sick-day excuse entry for make.fun.

Gate: UTF-8 text, 1 to 160 characters, not only whitespace.
Judge: funniest one-line excuse for calling in sick to work,
with the cleanest, hardest-landing punchline.
"""

import os

# Revised pick after comparing variants (body filing for PTO, immune
# system calling a meeting, virus paying rent in the sinuses, fever
# dreams asking for a raise): this one lands fastest. One premise,
# three beats — a violent sneeze, the soul logging out, then the
# deadpan bureaucratic punchline that recovery is stuck in an IT
# password-reset queue for exactly one sick day. At 100 characters
# it is also shorter than the PTO draft, which helps the size
# tie-break, and it reads unmistakably as an excuse to a boss.
ENTRY = (
    "Can't come in — I sneezed so hard my soul logged out, "
    "and IT says the password reset takes 24 hours."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
