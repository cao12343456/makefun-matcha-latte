import os

ENTRY = 'Sift 4g matcha into a bowl. Whisk with 40g water at 75C until glossy and foamy, no clumps. Fill a 350ml glass with 120g ice, add 150g cold whole milk and 12g honey syrup (1:1 honey to hot water), stir once. Pour the matcha slowly over the back of a spoon for clean layers. Rest 30 seconds, stir three times, drink immediately.'


def main():
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
