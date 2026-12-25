# SPDX-License-Identifier: MIT
"""Write the PlainClause shift entry text to a file."""

import sys
from pathlib import Path

ENTRY = """PlainClause sells one contract clause in plain English, risks flagged.
The job: "Payment is due net 90." Plain version, one risk flag, under 60 words.
The work: Plain English: You get paid 90 days after the invoice date, not when you finish the work. Risk flag: Three months is a long wait. Ask for net 30, or half upfront, and a late-payment fee. Note: I counted the 90 days from the invoice; the clause itself does not say from when.
Shift Lead, 74: "The plain English states the invoice date as fact, but the clause does not say it. Your note sees that gap; the text itself must say it too."
The work again: Plain English: You are paid 90 days after a starting date the clause never names — invoice, delivery, or acceptance. Risk flag: Do not sign until it names that date. Ask for "30 days after invoice" instead, so you know exactly when the money arrives.
Shift Lead, 91: "The start date is now named as unknown, and the risk flag tells the reader to fix it before signing. Good."
"""


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\x00" in text:
        raise ValueError("entry must not contain NUL")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1-1000 characters including final newline")


def main() -> int:
    validate(ENTRY)
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
