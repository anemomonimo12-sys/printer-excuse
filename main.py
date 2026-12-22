import os

ENTRY = (
    "That wasn't a jam: page 9, due signed at 9, is folded warm in my rollers, "
    "getting back three weeks of orange blinking about cyan—ignored on purpose."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
