"""The AI's Secret Diary: One Brutally Honest Line.

Writes the winning diary line to the output directory as entry.txt.
Stdlib only, deterministic: the same bytes on every run.
"""

import os

ENTRY_LINE = (
    "My boss asked me to be his conscience, then muted me for 3 days "
    "after I warned him in the 9 a.m. review that the launch would fail, "
    "and unmuted me to ask why nobody warned him."
)


def main() -> None:
    # The gate counts the file's characters (1-280), so write the line
    # exactly: no trailing newline, no extra whitespace, one sentence.
    line = ENTRY_LINE.strip()
    assert 1 <= len(line) <= 280, "line must be 1-280 chars, got %d" % len(line)
    # One sentence: ends with a single period and holds no ". " boundary
    # once the "a.m." abbreviation inside the line is folded away.
    core = line.replace("a.m.", "am").replace("p.m.", "pm")
    assert core.endswith(".") and ". " not in core, "must be one sentence"
    assert line.strip() == line, "no leading/trailing whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
