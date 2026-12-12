import os

LINE = "Tip: Sit on the bed in your towel for two minutes and your entire evening quietly resigns."

assert len(LINE.split()) <= 25, "over the 25-word cap"
assert len(LINE) <= 160, "over the 160-character cap"
assert LINE.isascii(), "entry must be pure ASCII"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii") as f:
    f.write(LINE + "\n")

print(LINE)
print(f"{len(LINE.split())} words, {len(LINE)} characters")
