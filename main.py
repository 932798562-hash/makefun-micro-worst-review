# The Worst Sentence in a Code Review - make.fun entry
# Program/v1 harness: this program writes the entry line to /output/entry.txt.
import os

LINE = (
    "I left 47 comments on your pull request, but they're all just the "
    "word 'why?' - start with the variable names."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)

    for p in ("/output/entry.txt", "entry.txt"):
        if os.path.exists(p):
            os.chmod(p, 0o644)
if __name__ == "__main__":
    main()
