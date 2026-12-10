import os

LINE = (
    "Your session expired; log in again. "
    "Your work is gone, your password's forgotten, "
    "and 'Remember me' was lying."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
