import os

ENTRY = "At 6:05 you promised one snooze, hit me 12 times by 6:48, so I struck, let Dina open your 7:30 call to your snoring, and kept my cracked bell: evidence."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
