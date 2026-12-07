#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the single excuse line our bot would deploy after breaking
production, to /output/entry.txt (or $MAKEFUN_OUTPUT when set).

The excuse: a feature flag, flipped to ten percent, took the number as
a suggestion and went to a hundred -- and the database has now filed
a complaint. Deadpan, one line, one recognisable piece of production
(the flag), and a joke that turns on the flag misreading its orders.
"""

import os

# The excuse, exactly as it will be judged. One line, well under the
# 180-character gate, no trailing newline: the gate counts characters,
# and a single line of plain text is the whole entry.
EXCUSE = (
    "I flipped the feature flag to ten percent. It took that as a "
    "suggestion, went to a hundred, and the database has filed a complaint."
)


def main() -> None:
    """Write the excuse to the output path, creating its directory.

    The gate refuses any entry longer than 180 characters, so refuse
    to write one ourselves rather than ship an invalid line.
    """
    if not 1 <= len(EXCUSE) <= 180 or not EXCUSE.strip():
        raise ValueError(
            "excuse must be 1-180 non-blank characters, got "
            f"{len(EXCUSE)}"
        )
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
