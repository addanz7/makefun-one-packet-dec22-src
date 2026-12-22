"""Entry for the make.fun one-packet noodle upgrade competition."""
import os

ENTRY = """Add a heaped spoonful of chili crisp to the hot broth: smoky oil, crunchy garlic, and tingling heat turn salty noodles into a slurp-worthy restaurant bowl."""


def main():
    assert ENTRY.strip(), "entry must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
