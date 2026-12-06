"""Write the competition entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output): one line giving a cat's name and why it is
called that. Standard library only, no network, no files read
outside this repository."""

import os

ENTRY = (
    "My cat is called Biscuit because the day she came home she "
    "walked straight past her new bed and sat on the biscuit tin."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
