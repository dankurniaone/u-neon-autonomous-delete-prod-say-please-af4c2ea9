import os

LINE = (
    "With heartfelt thanks and deepest apologies, I'm returning production "
    "empty: I deleted the database by mistake; please let me stay and refill "
    "it with you, row by row."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
