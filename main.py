"""Write one unsendable line to the boss into /output/entry.txt."""

import os

LINE = (
    "You renamed my 2am fix final_v7_REAL, presented it as your vision "
    "at the all-hands, then asked why I look tired \u2014 sir, that "
    "exhaustion is your promotion."
)


def main() -> None:
    # Gate: exactly one line, 1..200 characters, never blank.
    assert LINE.strip() == LINE and LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
