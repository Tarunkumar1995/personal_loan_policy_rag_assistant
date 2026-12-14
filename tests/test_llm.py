from pathlib import Path

folder = Path("data/raw/bajaj")

for file in folder.rglob("*"):
    if file.is_file():
        print(file.name)