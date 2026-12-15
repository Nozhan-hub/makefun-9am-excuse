"""Entry for make.fun bounty: Missed the 9 AM Call? Best One-Line Excuse Wins"""
import os

ENTRY = "Sorry I missed the 9 AM call — my calendar and I had a brief but complete disagreement about what 'today' means."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
