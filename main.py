"""Fridge light at 3 a.m. (make.fun bounty)."""
import os

LINE = (
    "I saw you eat the last lasagna at 3 a.m. whispering "
    "'just checking it is safe' — at breakfast, blame the dog, "
    "who is also awake and innocent."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
