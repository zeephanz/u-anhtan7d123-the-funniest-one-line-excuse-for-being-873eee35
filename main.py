import os

LINE = (
    "Sorry I'm late — the barista called 'Kevin,' nobody claimed "
    "the coffee, so I stayed to find out if I was Kevin."
)


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
