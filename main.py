# Entry polished after a first run.
# Entry polished after a first run.
"""make.fun bounty entry for an unmistakably self-incriminating bug report."""

import os

ENTRY = "BUG: app deleted the file I explicitly told it to delete; please restore my confidence and not the file."

assert len(ENTRY) <= 160


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
