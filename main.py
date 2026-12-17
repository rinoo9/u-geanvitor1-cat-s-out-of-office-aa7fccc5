"""Write the cat's out-of-office auto-reply to entry.txt."""

import os

LINE = (
    "Auto-reply: Dana's in Bali until Monday, so I promoted myself "
    "to manager, raised my tuna to two cans at 4 p.m., and fired "
    "the vacuum for insubordination."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
