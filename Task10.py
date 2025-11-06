
def checkID():
    document = str(input("Did you bring your ID?: y/n: "))
    if document == "y" or document == "yes":
        return True
    elif document == "n" or document == "no":
        return False
    else:
        print("Entry not valid, try again with y/yes or n/no: ")
        checkID()


def checkAge():
    try:
        age = int(input("How old are you?: "))
        if age >= 18:
            if checkID():
                print("You can get inside, enjoy")
            else:
                print("Without ID you can't get in, sorry")
        else:
            print("Sorry, only 18 or more here")
    except ValueError:
        print("Option not valid, try again")
        checkAge()

checkAge()