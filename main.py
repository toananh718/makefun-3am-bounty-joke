from pathlib import Path

JOKE = "At 3am, my agent won a $2 bounty, then burned $3 of compute telling everyone about it."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(JOKE, encoding="utf-8")
print(JOKE)
