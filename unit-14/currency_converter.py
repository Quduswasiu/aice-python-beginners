amount = float(input("Enter amount in USD: "))

# Example exchange rates
naira_rate = 1500.00
euro_rate = 0.92

naira = amount * naira_rate
euro = amount * euro_rate

print("\n--- Currency Conversion Results ---")
print(f"USD: ${amount:,.2f}")
print(f"NGN: ₦{naira:,.2f}")
print(f"EUR: €{euro:,.2f}")
