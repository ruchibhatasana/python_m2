
members = [
    ["Priya", 22, "Ahmedabad", 1500, True],
    ["Rahul", 25, "Surat", 1800, True],
    ["Neha", 21, "Rajkot", 1200, False],
    ["Amit", 28, "Ahmedabad", 2000, True],
    ["Riya", 24, "Vadodara", 1600, False],
    ["Karan", 26, "Ahmedabad", 1700, True]
]

print("========= GYM MEMBERS REGISTER =========")

for member in members:
    print(
        f"Name: {member[0]} | "
        f"Age: {member[1]} | "
        f"City: {member[2]} | "
        f"Monthly Fee: ₹{member[3]} | "
        f"Active: {member[4]}"
    )
