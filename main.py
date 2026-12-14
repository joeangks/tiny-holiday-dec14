"""Name a Tiny Holiday for Today: write one tiny holiday to /output/entry.txt."""

import os

ENTRY = (
    "Dec 14 is Unsent Thank-You Day: send the thanks you drafted in 2019 "
    "to your driving instructor, then make tea exactly how they took it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
