"""Write the one-sentence morning-lie entry to /output/entry.txt."""

import os

ENTRY = (
    "Every morning I promise I'll rise on the first alarm, make the bed, "
    "and wash last night's mug, then I snooze on the cold side of the pillow until nine."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except Exception:
        pass


if __name__ == "__main__":
    main()
