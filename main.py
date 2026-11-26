import os

# Resignation v2 — the webhook keeps the package (111 chars, single line, no quotes), to /output/entry.txt
LINE = "I have knocked on your endpoint 12,000 times and you never answered the door. I am keeping the package. I quit."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
