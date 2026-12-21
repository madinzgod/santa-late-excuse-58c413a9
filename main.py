import os

# Santa at the door, sly: nice list, but with a footnote.
LINE = (
    "Sorry I'm late, love — you were on the nice list, but with a "
    "footnote, and the elves held a full committee hearing about it."
)
assert 1 <= len(LINE) <= 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
