import os

entry = "Molasses. Even my loading spinner needs a loading spinner."

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
except PermissionError:
    pass

print(entry)
