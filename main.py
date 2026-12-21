import os

# Santa at the door, frazzled: caught and interrogated.
LINE = (
    "Sorry I'm late — I was detained by a toddler with a flashlight "
    "and excellent questions. No comment on the beard."
)
assert 1 <= len(LINE) <= 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
