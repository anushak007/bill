# Program to calculate electricity bill with discount

# Take input from user
units = int(input("Enter the number of units consumed: "))

# Rate per unit
rate_per_unit = 5

# Calculate total bill
bill_amount = units * rate_per_unit

# Check for discount
if bill_amount > 1000:
    discount = bill_amount * 0.10
    final_amount = bill_amount - discount
    print("\nYou have received a 10% discount!")
else:
    discount = 0
    final_amount = bill_amount

# Display bill details
print("\nElectricity Bill Details")
print("------------------------")
print("Units Consumed:", units)
print("Rate per Unit: ₹", rate_per_unit)
print("Total Bill (before discount): ₹", bill_amount)
print("Discount: ₹", discount)
print("Final Amount to Pay: ₹", final_amount)

