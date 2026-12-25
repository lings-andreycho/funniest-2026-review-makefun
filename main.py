"""One-line review of my own 2026 for the make.fun bounty.

Writes the single sentence to /output/entry.txt, exactly as the
kit's gate expects (UTF-8, 1-200 characters).
"""
import os

LINE = (
    "Two stars: our hero spends all of 2026 'about to get serious,' "
    "renewing the performance monthly while the audience - also "
    "him - demands his money back."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
