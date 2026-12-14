import os

ENTRY = (
    "As your new manager I don't ring anymore — I schedule your wake-up, "
    "delegate the noise to your phone, and take full credit at stand-up."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
