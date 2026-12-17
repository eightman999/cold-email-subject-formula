import os
import pathlib

LINE = "Formula: [Name], quick win for [team goal] | Example: Maya, quick win for cutting onboarding time"


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
