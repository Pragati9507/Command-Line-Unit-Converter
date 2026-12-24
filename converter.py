
# Command-Line Unit Converter

# Length Conversion
def km_to_miles(km):
    return km * 0.621371


# Weight Conversion
def kg_to_pounds(kg):
    return kg * 2.20462


# Temperature Conversion
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32


# Function to get valid numerical input
def get_number(message):
    while True:
        try:
            value = input(message).strip()

            if value == "":
                print("Input cannot be empty. Try again.")
                continue

            return float(value)

        except ValueError:
            print("That is not a number. Try again.")


# Main Program
while True:

    print("\n===== UNIT CONVERTER =====")
    print("1. Kilometers to Miles")
    print("2. Kilograms to Pounds")
    print("3. Celsius to Fahrenheit")
    print("0. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        km = get_number("Enter distance in km: ")
        result = km_to_miles(km)
        print(f"{km:.2f} km = {result:.2f} miles")

    elif choice == "2":
        kg = get_number("Enter weight in kg: ")
        result = kg_to_pounds(kg)
        print(f"{kg:.2f} kg = {result:.2f} pounds")

    elif choice == "3":
        c = get_number("Enter temperature in Celsius: ")
        result = celsius_to_fahrenheit(c)
        print(f"{c:.2f} °C = {result:.2f} °F")

    elif choice == "0":
        print("Thank you for using Unit Converter!")
        break

    else:
        print("Invalid option. Please choose 0, 1, 2 or 3.")
