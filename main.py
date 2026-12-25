from pathlib import Path

# A playful one-line excuse from a toaster that took "lightly golden" far too literally.
SENTENCE = "I burned your toast because you set me to 9 and called it 'lightly golden' — I was just following orders with enthusiasm."


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
