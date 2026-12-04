
balance = 25000
correct_pin = 1234
attempts = 0
max_attempts = 3

# Step 1: PIN Check

while attempts < max_attempts:
    pin = int(input("Enter your PIN: "))

    if pin == correct_pin:
        print("PIN correct! Welcome to ATM.")
        break
    else:
        attempts += 1
        remaining = max_attempts - attempts

        if remaining > 0:
            print(f"Wrong PIN! {remaining} attempts remaining.")
        else:
            print("Your card is blocked! 🔒")

# Step 2: ATM Transactions

if attempts < max_attempts:

    while True:

        print(f"\nYour current balance: {balance} tk")

        amount = int(input("Enter withdrawal amount: "))

        if amount == 0:
            print("Transaction cancelled.")
            break

        elif amount % 500 != 0:
            print("Please enter a multiple of 500 tk.")

        elif amount > 20000:
            print("Maximum withdrawal limit is 20,000 tk.")

        elif amount > balance:
            print("Insufficient balance!")

        else:
            # Step 3: Calculate Notes

            notes_1000 = amount // 1000
            remaining_amount = amount % 1000

            notes_500 = remaining_amount // 500

            # Step 4: Update Balance

            balance = balance - amount

            # Step 5: Print Receipt

            print("\n========== ATM RECEIPT ==========")
            print(f"Withdrawn Amount: {amount} tk")
            print(f"৳1000 Notes: {notes_1000}")
            print(f"৳500 Notes: {notes_500}")
            print(f"Remaining Balance: {balance} tk")
            print("=================================")

            # Step 6: Another Transaction?

            choice = input("Another transaction? (y/n): ").lower()

            if choice != "y":
                print("Thank you for using our ATM!")
                break
#PIN 1111, 2222, 3333 → কার্ড আটকে যাবে
#PIN 0000 তারপর 1234 → ঢুকতে দেবে (২য় চেষ্টায়)
#7500 তুললে → ৳1000 × 7টা, ৳500 × 1টা, বাকি ব্যালান্স ৳17,500
#2300 → "৳500-এর গুণিতক দিন"
#30000 → "একবারে সর্বোচ্চ ৳20,000"
#1500 → ৳1000 × 1টা, ৳500 × 1টা