import os

ENTRY = 'I did ring — you snoozed me nine times, whispered "five more minutes," and promoted me to co-conspirator.'

assert len(ENTRY) <= 160, len(ENTRY)
print(ENTRY)
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
except Exception:
    pass
