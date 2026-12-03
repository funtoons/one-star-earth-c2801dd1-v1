"""Write a one-star alien review of Earth to /output/entry.txt."""

import os

ENTRY = (
    "Booked the ocean-view suite; the locals keep their drinking water "
    "in the ocean and charge extra to take the salt out. "
    "One star: the minibar is 71% of the planet and still not included."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
