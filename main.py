import os

LINE = (
    "It's 2 AM, night 61 of you sighing at the salad and taking the cake "
    "behind it: I'm a fridge, darling, not your alibi."
)


def main():
    out = os.environ.get("ENTRY_OUT", "/output")
    path = out if out.endswith(".txt") else os.path.join(out, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
