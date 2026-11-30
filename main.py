"""One-Line Tech Roast — make.fun entry.

Writes a single pointed, funny jab at AI customer-support bots to
/output/entry.txt. Pure Python 3.13 standard library, no network,
no randomness: two runs produce byte-identical output.

Why this line: the setup promises the classic escape hatch (a human),
then snaps back to the bot — a specific, recognisable support-loop
frustration in one breath, with the repeated "escalated me" giving it
rhythm and a clean final beat.
"""

from pathlib import Path

ROAST = (
    "The AI support bot escalated me to a human, "
    "who escalated me straight back to the bot."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
