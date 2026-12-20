import os

LINE = 'Mom accidentally texted my boss my 2009 report card: "HE IMPROVED. MOSTLY. THE BITING STOPPED."'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
