contacts = {
    "Pavi": "9876543210",
    "Anu": "9123456789",
    "Ravi": "9988776655"
}
contacts["Kiran"] = "9012345678"

contacts["Anu"] = "9000000000"

print("Lookup Pavi:", contacts.get("Pavi", "Contact not found"))
print("Lookup Sita:", contacts.get("Sita", "Contact not found"))

for name, number in contacts.items():
    print("Contact:", name, "| Phone:", number)