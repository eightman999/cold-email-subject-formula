import os
import pathlib

LINE = "Formula: [Name], your [metric] vs [peer benchmark] | Example: Sara, your trial-to-paid rate vs the 31% median"


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
