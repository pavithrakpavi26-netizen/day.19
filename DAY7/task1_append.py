# journal_logger.py

name = input("Enter your name: ")
goal = input("Enter your Daily Goal: ")

with open("journal.txt", "a") as file:
    file.write(f"{name} - {goal}\n")

print("Saved to journal.txt ✅")
