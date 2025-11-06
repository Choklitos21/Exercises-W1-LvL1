
def calculate_price():
    while True:
        try:
            option = str(input("Select a flavor:\n1. Chocolate: $4.000\n2. Vanilla: $3.500\n").strip().lower())
            if option == "chocolate" or option == "1":
                topping = str(input("Do you want to add topping for an extra $1000? y/n: "))
                if topping.strip().lower() == "y" or topping == "yes":
                    print("Your total is $5.000")
                    break
                else:
                    print("Your total is $4.000")
                    break
            elif option == "vanilla" or option == "2":
                topping = str(input("Do you want to add topping for an extra $1000?: y/n"))
                if topping.strip().lower() == "y" or topping == "yes":
                    print("Your total is $4.500")
                    break
                else:
                    print("Your total is $3.500")
                    break
            else:
                print("Flavor not available, please select another one")
                calculate_price()
        except ValueError:
            print("Option not valid")
            calculate_price()
        break

calculate_price()