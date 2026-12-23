"""Filed Under Sent

One-sentence entry for the make.fun left-on-read bounty.
Writes the sentence to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), creating the directory if needed, and
prints it to stdout. Standard library only.

The entry is a single sentence of 111 characters, comfortably
inside the bounty's 1-240 character gate, with no links or handles.
"""

import os

ENTRY = "I read it in the shower with wet hands, drafted the perfect reply in my head, and my brain filed it under sent."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
