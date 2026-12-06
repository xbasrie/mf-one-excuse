import os

TEXT = "The boss fight is done — unfortunately it's fighting us: every time we fix the last bug, it respawns two more with better loot."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
