import os

PRICE = "$45,533"
REASONING = (
    "A 23.6% Fibonacci retrace of the $60,751 to $40,832 December "
    "swing as shorts cover into thin weekend liquidity."
)
ENTRY = f"{PRICE}. {REASONING}"


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
