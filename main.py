"""The fridge light reports what it saw at 3 a.m."""

WITNESS = "I saw you eat the last lasagna at 3 a.m."
ALIBI = "whispering 'just checking it is safe'"
FALLOUT = "at breakfast, blame the dog, who is also awake and innocent."


def build_line():
    # Witness statement first, cover story second.
    return " ".join([WITNESS, ALIBI, "—", FALLOUT])


def main():
    import os

    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
