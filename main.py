import os

LINE = (
    "Bitcoin beats AI stocks over the next 12 months: AI must keep buying the future "
    "at full price, while Bitcoin just sits there being scarce."
)

assert 1 <= len(LINE) <= 180, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
