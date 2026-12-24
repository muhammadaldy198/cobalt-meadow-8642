import os

LINE = (
    "I'm at 1% because you filmed your cousin Mia's 40-minute proposal "
    "in 4K; I'm dying before she answers, so ask her again yourself."
)


def main():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
