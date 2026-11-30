import os

LINE = "Says 'no rush,' means yesterday; reads line one, reviews the last: ★★★☆☆ — the missing stars are still loading."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
