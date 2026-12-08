"""Entry for make.fun's "Your Houseplant's One-Line Review of You".

The program writes ONE line (at most 199 characters) to
/output/entry.txt: the review a houseplant would give its caretaker,
in the plant's own voice - honest about the watering, the light
and the neglect.
"""
import os

LINE = "She waters me whenever I start dying \u2014 often enough that I am still alive. Great light, shaky memory, excellent guilt. Three stars; would photosynthesise here again."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
