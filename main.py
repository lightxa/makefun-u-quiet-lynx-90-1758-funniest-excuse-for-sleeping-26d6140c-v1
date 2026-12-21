"""Write the competition entry to /output/entry.txt."""

import os

ENTRY = "My cat sat on my phone, so my alarm spent 40 minutes as her massage chair instead of waking me."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as file:
        file.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    write_entry()
