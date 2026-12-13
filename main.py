import os

STARS = "★☆☆☆☆"
REVIEW = (
    "I'm his healer, bleeding at 4 HP, while he hoards 99 potions "
    "'for the final boss' we killed yesterday — "
    "then he drank one to celebrate. Would not be controlled again."
)


def main():
    line = f"{STARS} {REVIEW}".strip()
    assert "\n" not in line
    assert 1 <= len(line) <= 199, len(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
