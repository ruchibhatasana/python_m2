
members = [
    ["Priya", 22, "Ahmedabad", 1500, True],
    ["Rahul", 25, "Surat", 1800, True],
    ["Neha", 21, "Rajkot", 1200, False],
    ["Amit", 28, "Ahmedabad", 2000, True],
    ["Riya", 24, "Vadodara", 1600, False],
    ["Karan", 26, "Ahmedabad", 1700, True]
]

print("===== BEFORE UPDATES =====")

for member in members:
    print(member)

for member in members:
    if member[2] == "Ahmedabad":
        member[3] = member[3] + 200

members[0][4] = False

members[1][2] = "Rajkot"

print("\n===== AFTER UPDATES =====")

for member in members:
    print(member)
