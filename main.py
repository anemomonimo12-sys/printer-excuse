import os

ENTRY = (
    "I blinked orange 3 weeks about cyan this black-and-white form never uses, "
    "so I ate page 9, the signature page due at 9: that's my performance review of you."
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
