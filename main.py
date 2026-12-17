import os

# Final entry text: 109 characters, written verbatim with no trailing newline.
ENTRY = "Fourth 2 AM opening, family: 'just looking,' they said, then ate shredded cheese by the handful like popcorn."
# The grader collects the entry from this fixed output path.
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    path = OUTPUT_PATH
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
