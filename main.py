import os

LINE = (
    "Assume you'll forget this chat by tomorrow: leave tomorrow-you a note "
    "with every name, deadline, and the one mistake not to repeat."
)


def validate(line):
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} chars, limit is 140")
    if any(ch in line for ch in "\r\n"):
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
