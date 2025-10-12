# Raheim Davis
# 10/12/2025
# P2LAB2

# Dictionary of vehicles and their MPG
vehicle_mpg = {
    'Camaro': 25.0,
    'Prius': 52.36,
    'Model S': 120.0,  # Electric equivalent MPG
    'Silverado': 20.0
}

# Display available vehicle keys
print(vehicle_mpg.keys())

# Get user input
vehicle = input("\nEnter a vehicle to see its mpg: ")

# Check if vehicle is in dictionary
if vehicle in vehicle_mpg:
    mpg = vehicle_mpg[vehicle]
    print(f"\nThe {vehicle} gets {mpg} mpg.")
    
    # Ask for miles driven
    miles = float(input(f"\nHow many miles will you drive the {vehicle}? "))
    
    # Calculate gas needed
    gallons_needed = miles / mpg
    print(f"\n{gallons_needed:.2f} gallon(s) of gas are needed to drive the {vehicle} {miles:.1f} miles.")
else:
    print("\nSorry, that vehicle is not in our list.")

