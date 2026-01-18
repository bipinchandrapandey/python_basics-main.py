def is_leap_year(year: int) -> str:
    if year <= 0:
        return "Invalid year"
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        return "Leap year"
    return "Not a leap year"


try:
    given_year = int(input("Enter the year: "))
    print(f"{given_year}: {is_leap_year(given_year)}")
except ValueError:
    print("Please enter a valid integer year")
