# unit_converter.py - A self-contained Python Unit Converter
import sys

def celsius_to_fahrenheit(c):
    """Converts Celsius to Fahrenheit."""
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    """Converts Fahrenheit to Celsius."""
    return (f - 32) * 5/9

def to_meters(value, unit):
    """Converts ANY supported length unit TO METERS."""
    unit = unit.lower()
    if unit in ['meters', 'm']:
        return value
    elif unit in ['kilometers', 'km']:
        return value * 1000
    elif unit in ['miles', 'mi']:
        return value * 1609.34
    elif unit in ['feet', 'ft']:
        return value * 0.3048
    else:
        return None

def from_meters(value_in_meters, unit):
    """Converts a value FROM METERS to the target length unit."""
    unit = unit.lower()

    if unit in ['meters', 'm']:
        return value_in_meters
    elif unit in ['kilometers', 'km']:
        return value_in_meters / 1000
    elif unit in ['miles', 'mi']:
        return value_in_meters / 1609.34
    elif unit in ['feet', 'ft']:
        return value_in_meters / 0.3048
    else:
        return None

def display_menu():
    """Prints the main menu options to the console."""
    print("\n\n--- Python Unit Converter ---")
    print("1: Temperature (C/F)")
    print("2: Length (m/km/mi/ft)")
    print("3: Exit")
    print("-" * 30)

def get_valid_input(prompt, data_type=str):
    """Uses try/except to handle basic error checking for user input."""
    while True:
        try:
    
            user_input = data_type(input(prompt).strip())
            return user_input
        except ValueError:
            print("Invalid input. Please enter a valid number or option.")

def run_temperature_conversion():
    """Handles the full flow for temperature conversion."""
    print("\n--- Temperature Conversion (Units: C or F) ---")
    
    value = get_valid_input("Enter value: ", float)
    from_unit = input("Convert FROM unit (C/F): ").lower()
    to_unit = input("Convert TO unit (C/F): ").lower()

    if from_unit == 'c' and to_unit == 'f':
        result = celsius_to_fahrenheit(value)
        print(f"Result: {value} C is equal to {result:.2f} F")
    elif from_unit == 'f' and to_unit == 'c':
        result = fahrenheit_to_celsius(value)
        print(f"Result: {value} F is equal to {result:.2f} C")
    elif from_unit == to_unit:
        print(f"Result: {value} {from_unit.upper()} is equal to {value:.2f} {to_unit.upper()} (No conversion needed).")
    else:
        print("Error: Invalid temperature units selected. Please use C or F.")

def run_length_conversion():
    """Handles the full flow for length conversion."""
    print("\n--- Length Conversion (Units: m, km, mi, ft) ---")
    
    value = get_valid_input("Enter value: ", float)
    from_unit = input("Convert FROM unit (m/km/mi/ft): ").lower()
    to_unit = input("Convert TO unit (m/km/mi/ft): ").lower()

    value_in_meters = to_meters(value, from_unit)
    if value_in_meters is None:
        print(" Error: Unrecognized starting length unit.")
        return
    result = from_meters(value_in_meters, to_unit)

    if result is None:
        print("Error: Unrecognized target length unit.")
        return
    print(f" Result: {value} {from_unit} is equal to {result:.2f} {to_unit}")


def main():
    """The main control loop of the application."""
    while True:
        display_menu()
        choice = input("Select an option (1-3): ").strip()

        if choice == '1':
            run_temperature_conversion()
        elif choice == '2':
            run_length_conversion()
        elif choice == '3':
            print(" Exiting converter. Goodbye!")
            sys.exit()  
        else:
            print("Invalid selection. Please choose 1, 2, or 3.")

if __name__ == "__main__":
    main()