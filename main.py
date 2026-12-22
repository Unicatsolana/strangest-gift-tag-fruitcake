"""Write one fictional Christmas gift tag to /output/entry.txt."""

import os

TAG = (
    "To: Grandpa. From: the fruitcake you regifted in 1987. "
    "I outlived everyone. Your turn."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TAG)


if __name__ == "__main__":
    main()
