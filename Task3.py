score = 0
weeks = 0

def calculate_score():
    global score
    global weeks
    while True:
        try:
            days = int(input("How many days did you trained this week?"))
            weeks += 1
            if days >= 4:
                print("\n¡Excellent discipline! + 1 energy point")
                score += 1
                break
            elif 2 <= days <= 3:
                print("\nGood, but you can do better!")
                break
            elif days <= 1:
                print("\nDon't stop, you will be better")
                break
        except ValueError:
            print("Enter a valid digit!")
            calculate_score()


while True:
    calculate_score()
    stop = input("\nPress enter to stop, any digit to continue: ")
    if not stop:
        print()
        print(f"Your total score after {weeks} week/s is {score}")
        break





