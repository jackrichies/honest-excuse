from pathlib import Path

EXCUSE = (
    "I finished Tuesday, then renamed the same report FINAL_v2 through "
    "FINAL_v9 over four days to fake progress — and Sari in IT can pull "
    "every timestamp whenever she wants, so please call it version control."
)


def main():
    # One line, confessed before the timestamps testify.
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
