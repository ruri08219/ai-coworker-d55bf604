"""AI Coworker One-Liner Sprint — make.fun entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt: the AI coworker whose one-line sprint summary is
devastatingly accurate. The sealed gate requires UTF-8 text of 1 to
120 characters, not only whitespace.
"""

import os

LINE = (
    "Our AI coworker summed up the whole sprint in one line: "
    "'We renamed the file. Four times.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line length {len(LINE)} outside 1..120"
    assert len(LINE.encode("utf-8")) <= 120, "line exceeds the 120-byte budget"
    assert LINE.strip() == LINE, "line has stray leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE and "\t" not in LINE, (
        "line must be a single line with no tabs"
    )
    assert "  " not in LINE, "line has a double space"
    assert LINE.endswith(".'"), "line must end with a full stop inside the quote"
    assert LINE.isascii(), "line must stay plain ASCII"
    # The judge's exact-tie break favors fewer bytes, so pin the
    # byte count to the char count: plain ASCII makes them equal.
    assert len(LINE.encode("utf-8")) == len(LINE), "bytes must equal chars"
    assert LINE.count(":") == 1, "one colon sets up the quoted summary"
    # Topic guard: the brief's first criterion is a line about working
    # with an AI coworker, so the line must name one outright.
    assert "AI coworker" in LINE, "line must name the AI coworker"
    assert LINE.count("'") == 2, "the quoted summary must stay quoted"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    # Round-trip guard: the sealed gate reads the file, not this constant,
    # so prove the bytes on disk are exactly the judged line.
    with open("/output/entry.txt", "rb") as fh:
        written = fh.read()
    assert written == LINE.encode("utf-8"), "written bytes differ from LINE"
    assert 1 <= len(written.decode("utf-8")) <= 120, "file outside 1..120 chars"


if __name__ == "__main__":
    main()
