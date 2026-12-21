import os

# Santa at the door, frazzled: wrong house, warm thanks, cocoa trap.
LINE = (
    "Sorry I'm late — I delivered to the wrong house first, and they "
    "thanked me so warmly I stayed for cocoa and a full life update."
)
assert 1 <= len(LINE) <= 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
