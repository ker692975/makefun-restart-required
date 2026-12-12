#!/usr/bin/env python3
import os

LINE = "Restart required to install updates — yes, now. Your 40 unsaved tabs have been notified and are taking it personally."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()