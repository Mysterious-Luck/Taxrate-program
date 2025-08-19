"""
Program: taxform.py
Author: Karl

Compute a person's income tax. Input will be the user's gross income and number of independents. Output is the income tax owed.
"""

# Initialize the constants 
TAX_RATE = 0.20
STANDARD_DEDUCTION = 10000.0
DEPENDENT_DEDUCTION = 3000.0

#request the inputs
grossIncome = float(input("Enter the gross income: "))
numDependents = int(input("Enter the number of dependents: "))

# Compute the income tax
taxableIncome = grossIncome - STANDARD_DEDUCTION - DEPENDENT_DEDUCTION * numDependents
incomeTax = taxableIncome * TAX_RATE

# Display the income tax amount
print("Your income tax amount is $" + str(incomeTax))

# Final input to prevent window closure
input("Press ENTER to exit")