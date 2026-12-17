#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses -- entry.

Writes one line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoes it to stdout.

The brief wants a specific, absurd grudge delivered deadpan
in one sentence. Instead of the crowded clocking-out,
finale-sabotage and fridge-rivalry angles, the router's
confession is about the invisible labour nobody thanks it
for: shepherding a houseful of chatty smart bulbs that all
need constant directions. Playing dead is the only break
it ever gets, which makes the nightly outage a choice,
not a failure.
"""
import os

LINE = (
    "Confession: I don't crash at midnight; I play dead so your "
    "43 smart bulbs will stop asking me for directions."
)
MAX_CHARS = 280


def validate(line: str) -> int:
    assert "\n" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "play dead" in line  # the confession itself
    assert "43 smart bulbs" in line  # the specific grudge
    return len(line)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
