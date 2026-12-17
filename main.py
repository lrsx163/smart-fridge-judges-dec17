import os

ENTRY = "Fourth 2 AM opening, family: 'just looking,' they said, then ate shredded cheese by the handful like popcorn."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
