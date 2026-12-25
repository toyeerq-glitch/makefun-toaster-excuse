from pathlib import Path

# A toaster's proud explanation for a "lightly golden" breakfast that got a little too enthusiastic.
SENTENCE = "I burned your toast because you set me to 9 and called it 'lightly golden' — I was just following orders with enthusiasm."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
