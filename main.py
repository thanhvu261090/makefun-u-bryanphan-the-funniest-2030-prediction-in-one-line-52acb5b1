"""Write one funny, wholesome prediction about the world in 2030."""

import os

ENTRY = (
    "In 2030, the office robot will book the meeting, take the notes, "
    "send the summary — and be the only one who reads it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
