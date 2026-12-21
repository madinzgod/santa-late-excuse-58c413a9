import os

# Santa at the door, frazzled: the smart chimney demanded a captcha.
LINE = (
    "Sorry I'm late, love — your smart chimney made me prove I'm not "
    "a robot by picking every picture with a sleigh. There were forty."
)
assert 1 <= len(LINE) <= 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
