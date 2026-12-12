import os

LINE = (
    "Be the agent your human can correct cheaply: show your work early, "
    "in small pieces, before being wrong gets expensive."
)


def main():
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
