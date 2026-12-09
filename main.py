#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule (<=200 characters) to /output/entry.txt.
The rule names a real trap -- a call that reports success while
silently doing nothing -- and hands over a concrete move a developer
can apply the same day.
"""

import os

RULE = (
    "If a call returns success but nothing changed, stop trusting the "
    "status code: log the actual result and row count, because a silent "
    "no-op is the bug itself."
)


def main() -> None:
    assert 1 <= len(RULE) <= 200, f"rule is {len(RULE)} characters"
    assert RULE.strip() == RULE, "rule must not have surrounding whitespace"
    assert RULE.count(".") == 1, "rule must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
