"""Hot take entry: one blunt sentence about AI coding agents."""

# One sentence, no hedging: the take stands exactly as written below.
import os

ENTRY = "AI coding agents did not make junior developers obsolete; they made senior developers finally admit most of the job was copy-pasting Stack Overflow with confidence."

OUTPUT_DIR = "/output"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
