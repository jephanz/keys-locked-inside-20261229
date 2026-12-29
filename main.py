"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "I only stayed inside because you keep calling the fob 'the real key' "
    "and I needed one evening where you stood on the porch begging me by name."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
