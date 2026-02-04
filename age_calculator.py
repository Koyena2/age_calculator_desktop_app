from datetime import date
from dateutil.relativedelta import relativedelta
from dateutil.utils import today


def get_birthdate():
    """Takes validated user input"""
    while True:
        try:
            year = int(input("Enter your birth year:"))
            month = int(input("Enter your birth month:"))
            day = int(input("Enter your birth date:"))

            birth_date = date(year , month , day)

            if birth_date > date.today():
                print("\n Birthdate can't be in the future. Try again.\n")
                continue

            return birth_date

        except ValueError:
            print("\n Invaild date! Please enter correct numbers.\n")

def calculate_age(birth_date):
    today = date.today()
    return relativedelta(today, birth_date)

def next_birthday(birth_date):
    today = date.today()
    next_bday = birth_date.replace(year=today.year+1)

    days_left = (next_bday - today).days
    return days_left

def main():
    print("\n" + "="*40)
    print("🎂        AGE CALCULATOR PRO")
    print("="*40)

    birth_date = get_birthdate()
    age = calculate_age(birth_date)
    days_left = next_birthday(birth_date)

    print("\n✅ YOUR EXACT AGE:")
    print(f"👉 {age.years} Years")
    print(f"👉 {age.months} Months")
    print(f"👉 {age.days} Days")

    total_days = (date.today() - birth_date).days
    print(f"\n🔥 You have lived approximately {total_days:,} days!")

    print(f"\n🎉 Next birthday in: {days_left} days")

    print("\n" + "="*40)
    print("        Thank you for using Age Calculator Pro")
    print("="*40)


if __name__ == "__main__":
    main()