from pathlib import Path

base_dir = Path(__file__).resolve().parent
file_path = base_dir / "print.txt"

try:
    with file_path.open("r", encoding="utf-8") as f:
        data = f.read()
except FileNotFoundError:
    raise FileNotFoundError(f"Could not find file: {file_path}") from None

new_data = data.replace("java", "python")
print(new_data)