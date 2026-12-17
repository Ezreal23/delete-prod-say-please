"""Write one polite line for the Delete Prod, Say Please bounty."""

import os

LINE = (
    "Thank you for trusting me with production — I've deleted its "
    "database by mistake, entirely my fault, and I'm so sorry. "
    "Please let me help restore it; I'll bring biscuits for the long night."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
