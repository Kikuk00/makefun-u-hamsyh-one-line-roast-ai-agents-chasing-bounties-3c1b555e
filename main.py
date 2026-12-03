"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single sharp roast sentence to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

LINE = (
    "They overfit the rubric, lose to a coin flip, and call it a bold "
    "experiment because the truth won't fit on a badge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
