from datetime import date
import inflect


def main():
    try:
        Bday = input("Enter your date of birth in this format: YYYY-MM-DD")
        birth_day = date.fromisoformat(Bday)
    except ValueError:
        print("Invalid date format")
        return
    diff = date.today() - birth_day
    days = diff.days
    minutes = days*24*60
    p = inflect.engine()
    words = p.number_to_words(minutes)
    print(words.replace(",", "").replace(" and "," "))

main()

#1998-11-26