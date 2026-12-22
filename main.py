import os

LINE = "3:07 a.m., left ankle dangling off the bed: five stars, no blanket, no security, rebooked."

assert 1 <= len(LINE) <= 100

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
