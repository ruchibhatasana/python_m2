
members = [
    ["Priya", 22, "Ahmedabad", 1700, True],
    ["Rahul", 25, "Surat", 1800, True],
    ["Neha", 21, "Rajkot", 1200, False],
    ["Amit", 28, "Ahmedabad", 2200, True],
    ["Riya", 24, "Vadodara", 1600, False],
    ["Karan", 26, "Ahmedabad", 1900, True]
]

while True:

    print("\n===== GYM MEMBERS MENU =====")
    print("1. Show All Members")
    print("2. Update Fee By Name")
    print("3. Remove By Name")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\n===== ALL GYM MEMBERS =====")

        for member in members:
            print(member)

    elif choice == "2":

        name = input("Enter member name: ")
        found = False

        for i in range(len(members)):
            if members[i][0].lower() == name.lower():

                new_fee = int(input("Enter new monthly fee: "))
                members[i][3] = new_fee

                print("Fee updated successfully!")
                found = True
                break

        if found == False:
            print("Member not found")

    elif choice == "3":

        name = input("Enter member name to remove: ")
        found = False

        for i in range(len(members)):
            if members[i][0].lower() == name.lower():

                removed = members.pop(i)
                print("Removed:", removed)

                found = True
                break

        if found == False:
            print("Member not found")

    elif choice == "4":

        print("Thank you! Program exited.")
        break

    else:
        print("Invalid choice! Please try again.")


# TEST OUTPUTS

# Test 1: Update fee
# Enter your choice: 2
# Enter member name: Priya
# Enter new monthly fee: 1800
# Fee updated successfully!

# Test 2: Remove member
# Enter your choice: 3
# Enter member name to remove: Rahul
# Removed: ['Rahul', 25, 'Surat', 1800, True]

# Test 3: Remove unknown member
# Enter your choice: 3
# Enter member name to remove: Zoya
# Member not found

# Test 4: Exit
# Enter your choice: 4
# Thank you! Program exited.
