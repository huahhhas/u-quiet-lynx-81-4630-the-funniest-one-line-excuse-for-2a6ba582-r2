import os

LINE = "I didn't hit snooze, I filed a nine-minute restraining order against today."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
