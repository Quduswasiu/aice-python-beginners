# Math Functions and Financial Report

import math

# Financial data
revenue = 1250000.75
expenses = 875450.25

# Calculate profit
profit = revenue - expenses

# Calculate profit margin
profit_margin = (profit / revenue) * 100

# Built-in functions
rounded_profit = round(profit, 2)
highest_value = max(revenue, expenses)

# Math function
square_root = math.sqrt(2025)

# Display financial report
print("===== FINANCIAL REPORT =====")
print(f"Total Revenue: ₦{revenue:,.2f}")
print(f"Total Expenses: ₦{expenses:,.2f}")
print(f"Net Profit: ₦{rounded_profit:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")
print(f"Highest Value: ₦{highest_value:,.2f}")
print(f"Square Root of 2025: {square_root:.2f}")
print("============================")
