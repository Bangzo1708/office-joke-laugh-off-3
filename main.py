"""One-line office joke entry for make.fun.

Writes the chosen joke to /output/entry.txt: one line of plain
UTF-8 text with no trailing newline, so the file holds exactly
the joke and nothing else. Standard library only and fully
deterministic -- every run writes the same bytes.
"""

JOKE = "I asked HR for a raise and they gave me a mindfulness workshop, so now I'm calmly aware I'm underpaid."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if "\n" in JOKE or not 1 <= len(JOKE) <= 200:
        raise ValueError("joke must be a single line of 1-200 characters")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
