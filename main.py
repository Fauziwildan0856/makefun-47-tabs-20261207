"""47 Tabs, One Typo — make.fun entry.

Writes the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo, then reads it back and checks
it against the competition gate: UTF-8 text, 1 to 200 characters,
not only whitespace.
"""

import os

ENTRY = (
    "I opened 47 tabs because one typo had 47 possible meanings, "
    "and tab 47 \u2014 the one with the right meaning \u2014 "
    "is the only tab I closed by mistake."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory or a full file path.
    if output_dir.endswith(".txt"):
        path = output_dir
    else:
        path = os.path.join(output_dir, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read back and verify the gate: 1-200 chars, not only whitespace,
    # and exactly the entry we intended to write.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the intended entry"
    assert 1 <= len(written) <= 200, "entry length outside 1-200 characters"
    assert written.strip(), "entry is only whitespace"
    # The judge wants one line: no line breaks, no trailing newline.
    assert "\n" not in written and "\r" not in written, "entry is not a single line"
    # The joke's machinery must survive intact: the tally and the named tab.
    assert written.count("47") == 3, "entry lost its 47 tally / tab 47"
    assert written.endswith("by mistake."), "entry lost its closing punch clause"
    print(f"Wrote {len(written)} characters to {path}")


if __name__ == "__main__":
    main()
