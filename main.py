from pathlib import Path

line = "Tip: If life is stuck at 99%, jiggle the router, drink some water, and call the buffering 'character development.'"
print(line)
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
