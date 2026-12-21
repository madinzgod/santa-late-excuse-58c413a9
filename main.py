import os

# Santa at the door, warm: he stopped to protect the brand.
LINE = (
    "Sorry I'm late — a mall Santa was using my face without asking, "
    "so I stopped to protect the brand. He cried. I gave him a hug."
)
assert 1 <= len(LINE) <= 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
