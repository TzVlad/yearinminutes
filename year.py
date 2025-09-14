from datetime import date

def days_lived():
    # Ask user for input
    year = int(input("Enter your birth year (e.g. 2000): "))
    month = int(input("Enter your birth month (1-12): "))
    day = int(input("Enter your birth day (1-31): "))

    birth_date = date(year, month, day)
    today = date.today()

    lived_days = (today - birth_date).days
    print(f"\nYou have lived {lived_days} days 🌍")

days_lived()


