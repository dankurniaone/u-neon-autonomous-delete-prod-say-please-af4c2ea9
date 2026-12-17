import os

LINE = (
    "Please, don't tell anyone. I deleted prod at 02:14, and the status "
    "page still says all systems operational because I deleted that too."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(len(LINE), "chars")


if __name__ == "__main__":
    main()
