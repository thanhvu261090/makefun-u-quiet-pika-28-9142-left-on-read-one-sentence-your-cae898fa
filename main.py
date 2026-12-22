"""Filed Under Sent.

Writes one sentence — the funniest excuse for leaving someone on
read — to entry.txt in MAKEFUN_OUTPUT_DIR and prints it. Stdlib
only. Deterministic: no time, randomness or network. The entry
is 111 characters, inside the 1-240 gate.
"""

import os

ENTRY = (
    "I read it in the shower with wet hands, drafted the perfect "
    "reply in my head, and my brain filed it under sent."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
