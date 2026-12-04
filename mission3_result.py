
# School Result Sheet

# Step 1: Take number of students
n = int(input("Enter number of students: "))

# Step 2: Initialize variables
total = 0
highest = -1
lowest = 101

highest_name = ""
lowest_name = ""

pass_count = 0
fail_count = 0
a_plus_count = 0

# Step 3: Check if there are no students
if n == 0:
    print("Kono shikkharthi nei")

else:

    print("\n========== STUDENT RESULTS ==========")
    print(f"{'Name':<10} {'Marks':<10} {'Grade':<10} {'GPA':<10}")
    print("-------------------------------------")

    # Step 4: Take student information
    for i in range(n):

        name = input(f"\nEnter student {i+1} name: ")

        marks = int(input(f"Enter marks for {name}: "))

        # Step 5: Validate marks using while loop
        while marks < 0 or marks > 100:
            print("Invalid marks! Enter marks between 0 and 100.")
            marks = int(input(f"Enter marks for {name} again: "))

        # Step 6: Calculate grade and GPA
        if marks >= 80:
            grade = "A+"
            gpa = 5.00

        elif marks >= 70:
            grade = "A"
            gpa = 4.00

        elif marks >= 60:
            grade = "A-"
            gpa = 3.50

        elif marks >= 50:
            grade = "B"
            gpa = 3.00

        elif marks >= 40:
            grade = "C"
            gpa = 2.00

        elif marks >= 33:
            grade = "D"
            gpa = 1.00

        else:
            grade = "F"
            gpa = 0.00

        # Step 7: Update total marks
        total += marks

        # Step 8: Find highest marks
        if marks > highest:
            highest = marks
            highest_name = name

        # Step 9: Find lowest marks
        if marks < lowest:
            lowest = marks
            lowest_name = name

        # Step 10: Count pass and fail
        if marks >= 33:
            pass_count += 1
        else:
            fail_count += 1

        # Step 11: Count A+
        if grade == "A+":
            a_plus_count += 1

        # Step 12: Print individual result
        print(f"{name:<10} {marks:<10} {grade:<10} {gpa:<10.2f}")

    # Step 13: Calculate average
    average = total / n

    # Step 14: Print final summary
    print("\n========== CLASS SUMMARY ==========")

    print(f"Average marks: {average:.2f}")
    print(f"Highest marks: {highest} ({highest_name})")
    print(f"Lowest marks: {lowest} ({lowest_name})")
    print(f"Total passed: {pass_count}")
    print(f"Total failed: {fail_count}")
    print(f"Total A+ students: {a_plus_count}")
#৪ জন: রহিম 85, করিম 32, সুমি 67, জয়া 100

#গ্রেড → A+, F, A-, A+
#গড় → 71.00
#সর্বোচ্চ → জয়া (100)
#পাস 3 জন, ফেল 1 জন, A+ 2 জন