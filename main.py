import os

LINE = "Sorry I'm late: a six-year-old asked why the sky is blue, and 'because' felt like betraying science."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
