
def parkingAmount():
    try:
        hours = float(input("How many hours you leave your car at this parking: "))
        if hours < 0:
            print("Cannot be  negative number")
            parkingAmount()

        if hours > 5 and hours > 0:
            print(f"You have to pay ${(hours * 2000) + 5000}")
            return
        print(f"You have to pay ${hours * 2000}")
    except ValueError:
        print("Invalid entry, please try again: ")
        parkingAmount()

parkingAmount()