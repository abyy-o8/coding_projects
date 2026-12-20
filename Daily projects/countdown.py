from datetime import date

while True:
    raw = input("Enter target date (YYYY-MM-DD): ").strip()
    try:
        target = date.fromisoformat(raw)
        break
    except ValueError:
        print("Invalid format. Use YYYY-MM-DD, e.g. 2027-01-15.")

days_left = (target - date.today()).days

if days_left > 0:
    print(f"{days_left} days left until {target}")
elif days_left == 0:
    print("Today is the day!")
else:
    print(f"{abs(days_left)} days past {target}")
