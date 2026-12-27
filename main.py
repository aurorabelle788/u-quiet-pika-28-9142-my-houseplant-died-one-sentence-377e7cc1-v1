import os

SENTENCE = (
    "I died of thirst knowing my rank in this house: for your holiday, "
    "the dog got a sitter, the bins got a schedule, and I got a damp paper towel."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
