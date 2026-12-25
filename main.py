import os

OUTPUT_DIR = "/output"
ENTRY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
ENTRY = (
    "My 2026 is under recall: stuck snooze button, 214 unopened gym emails, "
    "savings dead by February, and the manufacturer — me — refuses refunds."
)


def validate_entry(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")


def main():
    validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
