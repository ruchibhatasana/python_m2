
members = [
    ["Priya", 22, "Ahmedabad", 1500, True],
    ["Rahul", 25, "Surat", 1800, True],
    ["Neha", 21, "Rajkot", 1200, False],
    ["Amit", 28, "Ahmedabad", 2000, True],
    ["Riya", 24, "Vadodara", 1600, False],
    ["Karan", 26, "Ahmedabad", 1700, True]
]

for member in members:
    if member[2] == "Ahmedabad":
        member[3] = member[3] + 200

members[0][4] = False
members[3][4] = False

print("===== BEFORE CLEAN-UP =====")
for member in members:
    print(member)

for member in members[:]:
    if member[4] == False:
        members.remove(member)

print("\n===== AFTER REMOVING INACTIVE MEMBERS =====")
for member in members:
    print(member)

removed_member = members.pop(0)

print("\nRemoved:", removed_member)

print("\n===== FINAL GYM MEMBERS =====")
for member in members:
    print(member)
