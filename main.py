"""Empty Mug, 3 PM: the refill text."""

import os

ENTRY = (
    "hi, it's me. your mug. we've survived two meetings and a spreadsheet "
    "together, but i'm empty and it's 3pm. one refill and i'll love you "
    "till 5?"
)


def main() -> None:
    assert len(ENTRY) < 159, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
