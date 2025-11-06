
def buyBooks():
    book_cost = 25000
    try:
        amount = int(input("How many books you wish to buy today?: "))
        student_status = str(input("Are you currently an student? y/n: ")).strip().lower()
        total = amount * book_cost
        if student_status == "y" or student_status == "yes":
            discount_code = str(input("If you have a discount code, please use it here, if not you can use  to continue: ")).strip().upper()
            if discount_code == "LIBRO10":
                print(f"You bought {amount} books, your total is {(total - (total * 0.15)) - ((total - (total * 0.15)) * 0.10)}")
                print(f"total: {total}, discount 15%: {total * 0.15}, discount 10%: {total * 0.10}")
                return
            print(f"You bought {amount} books, your total is {total - (total * 0.15)}")
            return
        print(f"You bought {amount} books, your total is {total}")
    except ValueError:
        print("Entry not valid, please try again")
        buyBooks()

buyBooks()