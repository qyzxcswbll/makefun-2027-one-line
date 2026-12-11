import os
line = "By Dec 31, 2027, AI agents will make more Bitcoin Lightning payments than humans, but they'll own less than 0.1% of all BTC — busy, not sovereign."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line)
print(line)
