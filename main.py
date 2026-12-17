import os

ENTRY = (
    "I was jealous of the puddles getting to stay on the ground, so I hid "
    "under the awning and watched you discover how much of you was "
    "waterproof. It was the shoes."
)


def main():
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
