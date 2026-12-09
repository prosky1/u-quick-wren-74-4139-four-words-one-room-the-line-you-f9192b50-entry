"""Write the single regretted line for this bounty to /output/entry.txt."""

import os

LINE = (
    "At Sunday dinner my sister hadn't told Mum yet. "
    '"Wait, we\'re both pregnant? Oh. Oh no — forget that. '
    'Who wants potatoes?"'
)


def check(line: str) -> str:
    """Guard the sealed gate: UTF-8 text, 1-140 characters, one line."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, gate allows 1-140")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> None:
    text = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
