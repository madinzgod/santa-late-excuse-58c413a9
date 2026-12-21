import os

# Santa at the door, sly and frazzled: locked out of his own sleigh,
# password delivered to nine recipients who cannot type it.
LINE = (
    "Sorry I'm late — Mrs. Claus changed the sleigh password and "
    "sent it to the reindeer. All nine. None of them have thumbs."
)
assert 1 <= len(LINE) <= 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
