import os

TEXT = (
    "1. Off heat now\u2014don't stir. Spoon pale top rice sideways into a wide bowl, "
    "stopping above the crust; leave the last inch. "
    "2. Spread shallow, uncovered 2 minutes, then lift-fluff, never press. "
    "3. Drape a damp towel over it 5 minutes to pull out burnt smell; serve clean grains."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
