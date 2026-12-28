"""Write one polite microwave rule (104 of 160 chars) to /output/entry.txt."""

import os

# Politeness first; the fish clause is non-negotiable.
LINE = (
    "Please cover your soup, wipe your splatters, and never "
    "microwave fish unless you also brought apologies."
)


def main() -> None:
    out_dir = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
