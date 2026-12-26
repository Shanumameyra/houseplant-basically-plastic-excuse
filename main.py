import os

TEXT = (
    "In my defence, you told the cat-sitter I was 'basically plastic,' "
    "so she dusted me, praised my realism, and left me to die "
    "with excellent posture."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
