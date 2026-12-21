import os

# Santa at the door, frazzled: betrayed by the doorbell camera.
LINE = (
    "Sorry I'm late — your doorbell camera kept announcing 'motion "
    "detected', so I had to sneak past my own sleigh three times."
)
assert 1 <= len(LINE) <= 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
