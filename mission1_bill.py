
name = input("Enter customer name: ")
units = float(input("Enter total units: "))

if units < 0:
    print("unit can not be minus")

else:
    print("ELECTRICITY BILL")
    print(f"Customer Name: {name}")
    print(f"Total Units: {units:.0f}")

    print("Unit Breakdown")

    if units <= 75:
        cost1 = units * 5
        electricity_cost = cost1

        print(f"1-75 Units: {units:.0f} x 5 = Tk {cost1:.2f}")

    elif units <= 200:
        cost1 = 75 * 5
        cost2 = (units - 75) * 7
        electricity_cost = cost1 + cost2

        print(f"1-75 Units: 75 x 5 = Tk {cost1:.2f}")
        print(f"76-{units:.0f} Units: {units-75:.0f} x 7 = Tk {cost2:.2f}")

    elif units <= 300:
        cost1 = 75 * 5
        cost2 = 125 * 7
        cost3 = (units - 200) * 8
        electricity_cost = cost1 + cost2 + cost3

        print(f"1-75 Units: 75 x 5 = Tk {cost1:.2f}")
        print(f"76-200 Units: 125 x 7 = Tk {cost2:.2f}")
        print(f"201-{units:.0f} Units: {units-200:.0f} x 8 = Tk {cost3:.2f}")

    else:
        cost1 = 75 * 5
        cost2 = 125 * 7
        cost3 = 100 * 8
        cost4 = (units - 300) * 10

        electricity_cost = cost1 + cost2 + cost3 + cost4

        print(f"1-75 Units: 75 x 5 = Tk {cost1:.2f}")
        print(f"76-200 Units: 125 x 7 = Tk {cost2:.2f}")
        print(f"201-300 Units: 100 x 8 = Tk {cost3:.2f}")
        print(f"Above 300 Units: {units-300:.0f} x 10 = Tk {cost4:.2f}")

    demand_charge = 50
    subtotal = electricity_cost + demand_charge
    vat = subtotal * 0.05
    total_bill = subtotal + vat

    
    print(f"Electricity Cost: Tk {electricity_cost:.2f}")
    print(f"Demand Charge: Tk {demand_charge:.2f}")
    print(f"Subtotal: Tk {subtotal:.2f}")
    print(f"VAT (5%): Tk {vat:.2f}")
    print(f"TOTAL BILL: Tk {total_bill:.2f}")

# ০ ইউনিট → মোট ৳52.50
# ৫০ ইউনিট → মোট ৳315.00
# ১৫০ ইউনিট → মোট ৳997.50
#৩৫০ ইউনিট → মোট ৳2730.00
#-২০ ইউনিট → এরর মেসেজ
  
