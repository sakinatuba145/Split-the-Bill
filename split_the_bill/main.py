print("Welcome to the Split the Bill!")
total_bill = int(input("What was the total bill? $"))
tip_percentage = int(input("What percentage tip would you like to give? 10 / 12 / 15 "))
people = int(input("How many people to split the bill? "))

percentage = 100 / tip_percentage
total_and_percentage = percentage + total_bill
total = total_and_percentage / people

print(f"Each person should pay: {total}")