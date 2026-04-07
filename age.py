from datetime import datetime


def calculate_age():
    current_date = datetime.today()
    date_of_birth = input(
        'Give me a date to calculate the age (DD-MM-YYYY)')
    dob_stripped = datetime.strptime(date_of_birth, '%d-%m-%Y')
    age = current_date.year - dob_stripped.year
    if current_date.month < dob_stripped.month:
        age -= 1
    elif current_date.month == dob_stripped.month and current_date.day < dob_stripped.day:
        age -= 1
    print(age)
    return age


calculate_age()
