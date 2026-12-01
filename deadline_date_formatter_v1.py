# Deadline Date Formatter - Version 2
# Added date formatting using the datetime module

from datetime import date

title = input("Enter event title: ")
year = int(input("Enter year: "))
month = int(input("Enter month: "))
day = int(input("Enter day: "))

try:
    # Create a date object (this also checks that the date is valid)
    event_date = date(year, month, day)

    month_name = event_date.strftime("%B")   # e.g., June
    weekday = event_date.strftime("%A")      # e.g., Wednesday

    print("\nFormatted Output:")
    print("Event:", title.strip().upper())
    print(f"Date: {month_name} {event_date.day}, {event_date.year}")
    print("Year:", event_date.year)
    print("Month:", month_name)
    print("Day:", event_date.day)
    print("Weekday:", weekday)
except ValueError:
    print("\nInvalid date. Please check the year, month (1-12), and day.")
