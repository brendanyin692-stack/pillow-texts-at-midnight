from pathlib import Path

ENTRY = "Flip me to the cool side one more time and I leak audio of you losing fake arguments at 3 a.m."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="ascii")
    print(ENTRY)


if __name__ == "__main__":
    main()
