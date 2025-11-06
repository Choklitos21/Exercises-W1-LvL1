def check_price():
    try:
        age = int(input("Set your age: "))

        if age <= 0 or age > 120:
            print("Please enter a valid age.")
        elif age < 5:
            print("Your ticket is free!")
        elif 5 <= age <= 11:
            print("Your ticket costs $5.000")
        elif 12 <= age <= 59:
            print("Your ticket costs $8.000")
        elif age >= 60:
            print("Your ticket costs $4.000 (Senior discount)")

    except ValueError:
        print("Invalid input, please enter a number.")

check_price()