"""Write a one-line product review of being human."""

from pathlib import Path


REVIEW = (
    "Anxiety came preinstalled, sleep needs nightly charging, "
    "and my knees forecast rain — ★★☆☆☆, both stars for snacks."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
