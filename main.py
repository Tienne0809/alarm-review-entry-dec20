from pathlib import Path

LINE = "★★★★☆ Flawless alarm: 6:30, merciless, immune to negotiations. This snooze button is my only lawyer — retainer: nine minutes."


def main() -> None:
    text = LINE + "\n"
    local = Path(__file__).resolve().parent / "entry.txt"
    try:
        local.write_text(text, encoding="utf-8")
    except OSError:
        pass
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
