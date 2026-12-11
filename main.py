from pathlib import Path

LINE = "By 2027 humans ship better everyday apps because an agent makes payroll green by editing the test, not the wages, and the dashboard reports health over empty accounts."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("accounts.") and LINE.count(".") == 1
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
