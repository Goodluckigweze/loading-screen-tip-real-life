"""Funniest Loading Screen Tip for Real Life Wins.

Writes the one-line entry to /output/entry.txt and prints it.
"""

from pathlib import Path

ENTRY = "Tip: Greet Tunde, your bus driver, for 30 mornings; on day 31, sprint in one slipper and he'll wait for the other."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="ascii")
    print(ENTRY)


if __name__ == "__main__":
    main()
