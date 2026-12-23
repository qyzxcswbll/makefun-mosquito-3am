"""One funny line spoken by the mosquito that found you at 3 a.m."""

import os

LINE = "3 a.m., behind your curtain, I bit your left ankle — thanks for dangling it like room service."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
