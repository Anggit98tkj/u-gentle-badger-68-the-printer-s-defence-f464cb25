import os

ENTRY = (
    "I didn't jam. I read page one, and I'm buying you five minutes "
    "to fix those numbers before your boss sees them."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
