import os

ENTRY = (
    "ExcuseMe writes boss-proof late excuses in one tap: "
    "'My snooze button has tenure and a union.' "
    "Download free — arrive late, leave forgiven."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
