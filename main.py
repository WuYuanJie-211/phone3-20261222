import os

TEXT = "3% left: I will survive until you pull into the parking lot, then die the exact second you need your ticket."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
os.chmod("/output/entry.txt", 0o644)
