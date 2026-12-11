"""Write the Moon's one-line review to the scorer output directory."""

from pathlib import Path

# Daily tides and a brief solar eclipse give the Moon concrete observations.
# The sting is that people only go outside for the rare spectacle.
# Two short sentences keep the contrast sharp and the word count lean.
# The 140-character gate keeps the review within the submission limit.
# The one-line gate keeps the review on a single line.
ENTRY = "I pull their oceans every day. Cover the Sun for two minutes and suddenly I'm worth going outside for."


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
