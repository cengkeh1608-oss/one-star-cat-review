import os

ENTRY = (
    "One star. He pets a plastic mouse all day. "
    "It has never caught anything. I am right here."
)


def main():
    # Gate self-check: UTF-8 text, 1-130 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 130, "entry length out of gate range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
