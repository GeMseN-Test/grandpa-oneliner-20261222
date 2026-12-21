import os

LINE = (
    "I promised your boy a dime for every dandelion he pulled, honey. "
    "I'm out $4.60 and he's out back blowing the white ones."
)


def clean(text):
    # One line only: collapse any stray whitespace before writing.
    return " ".join(text.split())


def main():
    line = clean(LINE)
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
