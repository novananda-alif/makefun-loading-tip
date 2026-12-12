from pathlib import Path
opening = "Loading tip: if adulthood feels stuck at 99%,"
action = " try eating a snack, taking a nap,"
punchline = " and pretending the tutorial was optional."
tip = opening + action + punchline
print(tip)
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(tip + "\n", encoding="utf-8")
