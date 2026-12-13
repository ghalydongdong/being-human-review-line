import os

ENTRY = "Great graphics, awful battery: needs eight hours charging nightly, leaks from the eyes at sad scenes, no save points. ★★★☆☆"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
