import os

# Santa at the door, warm and frazzled: one kid turned cookies
# into a full pitch meeting, and Santa stayed for questions.
LINE = (
    "Sorry I'm late — one kid left milk, cookies, and a 47-slide "
    "presentation on why he deserves a pony. I stayed for the Q&A."
)
assert 1 <= len(LINE) <= 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
