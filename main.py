"""One-line excuse for sleeping through the alarm."""

import os

ENTRY = (
    "Apparently I sat up, looked my alarm dead in the eye, whispered "
    "'not today,' and have zero memory of the betrayal."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
