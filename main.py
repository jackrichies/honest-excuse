import os

EXCUSE = (
    "I finished the report on Tuesday, then renamed the same file "
    "FINAL_v2 through FINAL_v9 over four days so it would look like "
    "progress, and Sari in IT can pull every timestamp whenever she "
    "wants — please call it version control."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
