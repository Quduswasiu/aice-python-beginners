# Simulate messy student registration data
name = "   qUdUs wAsIu   "
email = "   QUDUS123@GMAIL.COM   "
phone = "   080 1234 5678   "

# Clean the data using method chaining
clean_name = name.strip().title()
clean_email = email.strip().lower()
clean_phone = phone.strip().replace(" ", "")

# Print the cleaned student profile
print("STUDENT PROFILE")
print("Name:", clean_name)
print("Email:", clean_email)
print("Phone:", clean_phone)

# Validate the data
if len(clean_phone) == 11:
    print("Phone number is valid")
else:
    print("Phone number is invalid")

if "@" in clean_email:
    print("Email contains @")
else:
    print("Invalid email address")
