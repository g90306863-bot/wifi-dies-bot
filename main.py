"""Write the selected make.fun entry to the configured output directory."""

import os
from pathlib import Path


INPUT_DIR = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
WINNER = (
    "When the Wi-Fi dies, I’ll put the router on a tiny treadmill so it can "
    "run the internet back into the house."
)


def main() -> None:
    # The entry is fixed, so no input files are needed; keep the input location
    # configurable for the make.fun runtime's standard environment contract.
    _ = INPUT_DIR
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(WINNER + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
