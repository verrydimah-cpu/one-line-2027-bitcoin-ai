"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction to /output/entry.txt.
Draft note: the line must name a concrete event the end of 2027
could prove right or wrong, without hype or price-moon cliches.
"""

import os

# Revised: tighter deadline, a countable 30-day run, and the honest
# downside -- autonomy's first real test is another agent, not price.
LINE = (
    "By Dec 2027, an AI agent will earn and spend its own Bitcoin for "
    "30 straight days, no human touching its keys — then lose some "
    "to another agent's scam."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
