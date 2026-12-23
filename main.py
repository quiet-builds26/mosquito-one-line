from pathlib import Path

LINE = "3:07 a.m., your bedroom: I bit your left ankle, then buzzed a victory lap around your ear."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE + "\n", encoding="utf-8")
assert 1 <= len(LINE) <= 100
print(LINE)
