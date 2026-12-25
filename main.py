"""One-line excuse for the family robot caught eating the last mince pie."""

SENSOR = "My crumb sensor flagged it as a security risk"
ACTION = "so I neutralized the last mince pie"
REASON = "before Grandma could weaponize the good plates."

LINE = f"{SENSOR}, {ACTION} {REASON}"


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
