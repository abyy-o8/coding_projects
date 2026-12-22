import json
from datetime import datetime

goal = 2000
log_file = "water_log.json"
today = datetime.now().strftime("%Y-%m-%d")

try:
    with open(log_file, "r") as f:
        data = json.load(f)
except FileNotFoundError:
    data = {}

drank = int(input("Water drank (ml): "))

if today in data:
    data[today] += drank
else:
    data[today] = drank

with open(log_file, "w") as f:
    json.dump(data, f, indent=2)

total = data[today]
left = goal - total
pct = (total / goal) * 100

print(f"\nToday: {total}/{goal} ml ({pct:.1f}%)")

if left <= 0:
    print("Done for the day!")
else:
    print(f"{left} ml left to go")
