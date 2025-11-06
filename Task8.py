
def calculateNotes():
    try:
        notes = []
        note = float(input("Whats your grade on your technical test?: 0.0 - 5.0: "))
        if note < 0 or note > 5.0:
            print("Your grade cannot be less than 0 or more than 5.0, try again")
            calculateNotes()
            return
        notes.append(note)

        note = float(input("Whats your grade on your logical test?: 0.0 - 5.0: "))
        if note < 0 or note > 5.0:
            print("Your grade cannot be less than 0 or more than 5.0, try again")
            calculateNotes()
            return
        notes.append(note)

        final_grade = (notes[0] * 0.7) +(notes[1] * 0.3)

        if final_grade > 3:
            print(f"Your final grade is: {final_grade:.1f}. APPROVED!")
        elif 2 < final_grade <= 3:
            print(f"Your final grade is: {final_grade:.1f}. UNDER REVIEW")
        else:
            print(f"Your final grade is: {final_grade:.1f}. FAILED")

    except ValueError:
        print("Value not valid, try again")
        calculateNotes()

calculateNotes()