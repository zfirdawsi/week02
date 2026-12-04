
total_seats = 40
ticket_price = 800

sold_tickets = 0
total_income = 0

while True:

    print("\n===== BUS TICKET COUNTER =====")
    print("1. ticket katun")
    print("2. baki seat dekhun")
    print("3. ajker hishab")
    print("4. counter bondho korun")

    choice = input("apnar option din: ")

    # Option 1: Ticket Booking
    if choice == "1":

        if total_seats == 0:
            print("HOUSEFUL! 🎉")
            continue

        quantity = input("KOYTA TICKET LAGBE ")

        if not quantity.isdigit():
            print("enter correct number ")
            continue

        quantity = int(quantity)

        if quantity <= 0:
            print("must be greater than zero")
            continue

        if quantity > total_seats:
            print(f"dukkhito, matro {total_seats} ta seat baki")
            continue

        print("\npassenger type:")
        print("1. general")
        print("2. student")
        print("3. kid")

        passenger_type = input("Select correct type of passenger: ")

        if passenger_type == "1":
            discount = 0
            passenger_name = "general"

        elif passenger_type == "2":
            discount = 20
            passenger_name = "student"

        elif passenger_type == "3":
            discount = 50
            passenger_name = "kid"

        else:
            print("Select correct type of passenger")
            continue

        # Calculate ticket price after discount
        subtotal = quantity * ticket_price

        discount_amount = subtotal * discount / 100

        final_price = subtotal - discount_amount

        # Extra discount for 5 or more tickets
        group_discount = 0

        if quantity >= 5:
            group_discount = 100

        final_price = final_price - group_discount

        # Update seat and sales information
        total_seats = total_seats - quantity

        sold_tickets = sold_tickets + quantity

        total_income = total_income + final_price

        # Print Receipt
        print("\n======= TICKET RECEIPT =======")
        print("Route: Dhaka → Chittagong")
        print("Passenger Type:", passenger_name)
        print("Number of Tickets:", quantity)
        print("Ticket Price:", subtotal)
        print("Discount:", discount_amount)
        print("Group Discount:", group_discount)
        print("Total Payable: ", final_price)
        print("Remaining Seats:", total_seats)
        print("==============================")

        if total_seats == 0:
            print("HOUSEFUL! 🎉")

    # Option 2: Available Seats
    elif choice == "2":

        print("remaining seats:", total_seats)

        if total_seats == 0:
            print("HOUSEFUL! 🎉")

    # Option 3: Daily Summary
    elif choice == "3":

        print("\n======= TODAY'S SUMMARY =======")
        print("total ticket sold:", sold_tickets)
        print("total income: ", total_income)
        print("remaining seats:", total_seats)
        print("===============================")

    # Option 4: Close Counter
    elif choice == "4":

        print("\ncounter is closed...")
        print("======= FINAL SUMMARY =======")
        print("total ticket sold:", sold_tickets)
        print("total income: ", total_income)
        print("remaining seats:", total_seats)
        print("thanks")
        break

    # Invalid Option
    else:
        print("Enter correct option")

#3টা ছাত্র টিকিট → ৳1920
#38টা সাধারণ টিকিট → "দুঃখিত, মাত্র 37টা সিট বাকি"
#5টা সাধারণ টিকিট → ৳3900 (৳4000 − ৳100)
#বাকি সিট → 32
#আজকের হিসাব → 8টা টিকিট, ৳5820
#মেনুতে 9 দিলে → "সঠিক অপশন দিন"
