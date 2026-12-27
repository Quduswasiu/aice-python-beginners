# Create a comma-separated string of African countries
countries = "Nigeria,Ghana,Kenya,South Africa,Egypt"

# Create a date in DD/MM/YYYY format
date = "27/12/2026"

# Split the countries
country_list = countries.split(",")

# Print individual countries
print("African Countries:")
for country in country_list:
    print(country)

# Split the date
date_parts = date.split("/")

# Print individual date components using indexes
print("Date:", date)
print("Day:", date_parts[0])
print("Month:", date_parts[1])
print("Year:", date_parts[2])
