from datetime import datetime

def days_until_birthday(birthday_str):
  
    today = datetime.today().date()
    bday = datetime.strptime(birthday_str, "%Y-%m-%d").date()

    bday_this_year = bday.replace(year=today.year)

    if bday_this_year < today:
        bday_this_year = bday.replace(year=today.year + 1)

    delta = bday_this_year - today
    return delta.days

my_birthday = "2000-12-25"   # change to your actual birthday
print(f"Days until birthday: {days_until_birthday(my_birthday)}")
