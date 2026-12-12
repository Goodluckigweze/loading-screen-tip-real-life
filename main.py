import os

LINE = "Tip: Respect your laundry chair: after 7 days the clothes gain squatter's rights and the chair is legally theirs."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
