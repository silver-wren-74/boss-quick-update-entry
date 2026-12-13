import os

LINE = "Mark, your Friday 6:03 p.m. 'quick question' gets my Monday 9:00 'quick update': I quit."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
