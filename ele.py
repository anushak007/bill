# bill
# Program to calculate electricity bill

# Take input from user
units = int(input("Enter the number of units consumed: "))

# Calculate bill
rate_per_unit = 5
bill_amount = units * rate_per_unit

# Display the bill
print("Electricity Bill Details")
print("------------------------")
print("Units Consumed:", units)
print("Rate per Unit: ₹", rate_per_unit)
print("Total Bill Amount: ₹", bill_amount)
