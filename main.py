"""One-line pitch for a bounty-winning agent on make.fun."""

import os

# Three-beat rhythm: makes the code / wins the bounty / leaves you the fun.
TAGLINE = (
    "My agent makes the code, wins the coding bounty, "
    "and leaves you the fun: make.fun."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
