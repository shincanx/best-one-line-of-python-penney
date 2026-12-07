import os

ONE_LINER = """import random;print(f"you pick HHT, I pick THH: I win {sum((lambda s:s.index('THH')<s.index('HHT'))(''.join(random.choices('HT',k=500)))for _ in range(999))//10}% of 999 coin races - second move beats first, about 3 in 4")"""


def main():
    # Guard the bounty gate before writing: the entry must be valid
    # Python and 1-500 characters of UTF-8 text.
    compile(ONE_LINER, "<entry>", "exec")
    assert 1 <= len(ONE_LINER.encode("utf-8")) <= 500
    assert "\n" not in ONE_LINER
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ONE_LINER + "\n")


if __name__ == "__main__":
    main()
