import os

SENTENCE = (
    "Sorry, after you called us 'the spare set' in front of the mailbox key "
    "on Tuesday, we took the latch clicking as our promotion to indoor keys."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
