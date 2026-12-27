# Create strings with extra whitespace and inconsistent capitalisation
name = "   qUdUs wAsIu   "
course = "   ELECTRICAL engineering   "

# Print original values
print("Original name:", repr(name))
print("Original course:", repr(course))

# Clean the strings
clean_name = name.strip().replace("  ", " ").title()
clean_course = course.strip().replace("  ", " ").title()

# Print cleaned values
print("Cleaned name:", clean_name)
print("Cleaned course:", clean_course)
