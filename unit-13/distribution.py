# Distributing Items Among Groups

total_items = 53
groups = 6

shares = total_items // groups
leftovers = total_items % groups

print("Total Items:", total_items)
print("Number of Groups:", groups)
print("Items Per Group:", shares)
print("Leftover Items:", leftovers)

# Check if a number is even or odd
number = 53

if number % 2 == 0:
    print(number, "is an even number")
else:
    print(number, "is an odd number")
