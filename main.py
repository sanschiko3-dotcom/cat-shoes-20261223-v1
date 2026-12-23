import os
from pathlib import Path

LINE = "Sorry I'm late — my cat slept in my shoe, it was still warm, and she stared at me like she was chairing this meeting and I was the agenda item."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
