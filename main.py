"""Write the one-line make.fun entry for bounty u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde."""

import os
import sys
from pathlib import Path

TEXT = "Four stars. My owner puts my empty bowl on the kitchen scale before filling it. I have watched for six years. I still think the scale is the one being fed."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
