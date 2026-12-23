"""One funny line spoken by the mosquito that found you at 3 a.m."""

# Why this line works, in my own notes:
# The joke opens with a timestamp everyone dreads, so the scene
# lands before any setup is needed. Naming a hiding spot in the
# room makes the mosquito feel smug, like it had a plan all along.
# Picking one precise bite location beats a vague complaint, and
# comparing a dangling ankle to room service flips the victim
# into an unwitting host. All of that has to fit in one short
# line, so every word earns its place or gets cut.

import os

LINE = "3 a.m., behind your curtain, I bit your left ankle — thanks for dangling it like room service."


# Delivery note: read it deadpan and unhurried, as if the
# mosquito is leaving a polite review rather than confessing.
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
