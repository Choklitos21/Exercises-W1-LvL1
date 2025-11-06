
def totalSaleSupermarket():
    try:
        units = int(input("Each item cost $2.000\nHow many items will you buy?: "))
        final_bill = units * 2000
        if units >= 30:
            print(f"Your final bill is {final_bill - (final_bill * 0.15)}")
            return
        elif units >= 10:
            if final_bill < 50000:
                print(f"Your final bill is {(final_bill - (final_bill * 0.05)) + 5000}")
                return
            else:
                print(f"Your final bill is {(final_bill - (final_bill * 0.05))}")
                return
        else:
            print(f"Your final bill is {final_bill + 5000}")
            return

    except ValueError:
        print("Invalid value, try again:")
        totalSaleSupermarket()

totalSaleSupermarket()