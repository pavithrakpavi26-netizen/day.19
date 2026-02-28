friends = {
    "friend1": {
        "name": "Arun",
        "age": 20,
        "favourite_destination": "Goa"
    },
    "friend2": {
        "name": "sneha",
        "age": 21,
        "favourite_destination": "Ooty"
    },
    "friend3": {
        "name": "preethi",
        "age": 22
    }
}
print("Favourite destination of Friend 2:",
      friends["friend2"]["favourite_destination"])
friends["friend3"]["favourite_food"] = "Biryani"
print("All details of Friend 1:", friends["friend1"])

raw_logs = ["ID01", "ID02", "ID01", "ID05", "ID02", "ID08", "ID01"]

unique_users = set(raw_logs)

print("Is ID05 in unique users?", "ID05" in unique_users)
print("Total log entries:", len(raw_logs))
print("Unique users:", len(unique_users))

print("Unique User IDs:", unique_users)