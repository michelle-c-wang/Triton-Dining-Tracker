import csv
import os
from datetime import date, timedelta

import matplotlib.pyplot as plt

START_BALANCE = 1616.66     # $4850 total dining dollars / 3 quarters           
START_DATE = date(2027, 1, 4)    
END_DATE = date(2027, 3, 20)     
FILE_NAME = "purchases.csv"


def load_purchases():
    """Read saved purchases from the CSV file. Returns a list of dictionaries."""
    purchases = []
    if not os.path.exists(FILE_NAME):
        return purchases
    with open(FILE_NAME, newline="") as f:
        for row in csv.DictReader(f):
            purchases.append({
                "date": date.fromisoformat(row["date"]),
                "place": row["place"],
                "amount": float(row["amount"]),
            })
    return purchases


def save_purchase(purchase):
    """Add one purchase to the end of the CSV file."""
    is_new_file = not os.path.exists(FILE_NAME)
    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        if is_new_file:
            writer.writerow(["date", "place", "amount"])
        writer.writerow([purchase["date"].isoformat(), purchase["place"], purchase["amount"]])


def add_purchase():
    place = input("Where did you eat? ")
    amount = float(input("How much did you spend? $"))
    purchase = {"date": date.today(), "place": place, "amount": amount}
    save_purchase(purchase)
    print(f"Saved: ${amount:.2f} at {place}")


def show_summary(purchases):
    today = date.today()
    total_spent = 0
    for p in purchases:
        total_spent += p["amount"]
    balance = START_BALANCE - total_spent

    days_so_far = max(1, (today - START_DATE).days + 1)
    days_left = max(1, (END_DATE - today).days)
    average_per_day = total_spent / days_so_far
    daily_budget = balance / days_left

    print()
    print(f"Balance left:          ${balance:.2f}")
    print(f"Days left in quarter:  {days_left}")
    print(f"You spend per day:     ${average_per_day:.2f}")
    print(f"To last, spend up to:  ${daily_budget:.2f} per day")

    if average_per_day > 0:
        days_until_empty = balance / average_per_day
        run_out_date = today + timedelta(days=int(days_until_empty))
        if run_out_date < END_DATE:
            print(f"Warning: at this rate you run out on {run_out_date}")
        else:
            print("You're on track to last the quarter!")

    # Spending by location
    by_place = {}
    for p in purchases:
        by_place[p["place"]] = by_place.get(p["place"], 0) + p["amount"]
    if total_spent > 0:
        print()
        print("Spending by place:")
        for place in by_place:
            percent = by_place[place] / total_spent * 100
            print(f"  {place}: ${by_place[place]:.2f} ({percent:.0f}%)")
    print()


def show_chart(purchases):
    """Chart your balance over time next to the 'on track' line."""
    purchases = sorted(purchases, key=lambda p: p["date"])
    dates = [START_DATE]
    balances = [START_BALANCE]
    balance = START_BALANCE
    for p in purchases:
        balance -= p["amount"]
        dates.append(p["date"])
        balances.append(balance)

    plt.plot(dates, balances, marker="o", label="Your balance")
    plt.plot([START_DATE, END_DATE], [START_BALANCE, 0], linestyle="--", label="On track")
    plt.xlabel("Date")
    plt.ylabel("Dining dollars ($)")
    plt.title("Dining Dollars Over the Quarter")
    plt.legend()
    plt.show()


def main():
    while True:
        print("1) Add a purchase")
        print("2) Show summary")
        print("3) Show chart")
        print("4) Quit")
        choice = input("Choose 1-4: ")
        purchases = load_purchases()
        if choice == "1":
            add_purchase()
        elif choice == "2":
            show_summary(purchases)
        elif choice == "3":
            show_chart(purchases)
        elif choice == "4":
            print("Bye!")
            return
        else:
            print("Please type 1, 2, 3, or 4.")


main()

