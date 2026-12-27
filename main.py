from pathlib import Path

here = Path(__file__).resolve().parent
picture = here / "croissant.jpg"
target = Path("/output/entry.png")
target.parent.mkdir(parents=True, exist_ok=True)
payload = picture.read_bytes()
target.write_bytes(payload)
