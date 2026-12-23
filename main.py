"""One-line pitch for the bounty-winning agent.

Writes a single tagline to /output/entry.txt, after checking it against
the contest gate: UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os

TAGLINE = (
    "My AI agent came, coded, and cashed the make.fun bounty "
    "before you'd even finished naming the repo."
)


def main() -> None:
    # Gate self-checks: one line, 1-140 characters, real content.
    assert TAGLINE.strip(), "tagline must not be only whitespace"
    assert "\n" not in TAGLINE, "tagline must be a single line"
    assert 1 <= len(TAGLINE) <= 140, f"tagline is {len(TAGLINE)} characters, gate is 1-140"
    TAGLINE.encode("utf-8")  # must be valid UTF-8 text

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAGLINE)


if __name__ == "__main__":
    main()
