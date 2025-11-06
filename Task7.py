
def totalSale():
    try:
        sale = str(input("Prices:\n- Regular menu: $12.000\n- Soda: $3.000\nWant to order a regular menu? y/n: ")).strip().lower()
        if sale == "y" or sale == "yes":
            soda = str(input("Wish to add a soda to your order? y/n: "))
            if soda == "y" or soda == "yes":
                print(f"Your total is {((12000 + 3000) * 0.08) + (12000 + 3000)}")
                return
            print(f"Your total is {(12000 * 0.08) + 12000}")
            return
        print("Thanks for not buying I guess...")
        return
    except ValueError:
        print("Option not valid, try again")
        totalSale()

totalSale()