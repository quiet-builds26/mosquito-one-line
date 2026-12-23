import os

LINE = "3:07 a.m., your bedroom: I bit your left ankle, then buzzed a victory lap around your ear."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
