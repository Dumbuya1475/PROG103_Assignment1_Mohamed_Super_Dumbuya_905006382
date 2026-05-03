# PROG103 Assignment 1: Community Data Processing System
# Name: Mohamed Super Dumbuya
# Purpose: Analyze community resource consumption to support SDG 11.

LOW_USAGE = 100
MODERATE_USAGE = 300


def display_options():
    """Display the menu options."""
    print("\n1. Add record")
    print("2. View records")
    print("3. Exit")


def get_menu_choice():
    """Prompt the user until a valid menu option is entered."""
    while True:
        display_options()
        choice = input("Enter an option number: ").strip()

        if choice in {"1", "2", "3"}:
            return choice

        print("Invalid option. Please choose 1, 2, or 3.")


def calculate_usage_level(liters):
    """Categorize daily water usage by number of liters."""
    if liters < LOW_USAGE:
        return "Low"
    elif liters <= MODERATE_USAGE:
        return "Moderate"

    return "High"


def add_records(records):
    """Add one or more household water usage records."""
    while True:
        household_name = input("\nEnter household name (or type 'done' to submit): ").strip()

        if household_name.lower() == "done":
            print("No record added." if not records else "Records saved.")
            return

        if not household_name:
            print("Household name cannot be empty.")
            continue

        usage = get_water_usage(household_name)
        status = calculate_usage_level(usage)
        records.append((household_name, usage, status))
        print(f"Record added for {household_name}.")


def get_water_usage(household_name):
    """Prompt the user until a valid water usage amount is entered."""
    while True:
        try:
            usage = float(input(f"Enter daily water usage for {household_name} (in liters): "))

            if usage < 0:
                print("Water usage cannot be negative.")
                continue

            return usage
        except ValueError:
            print("Invalid input. Please enter a numeric value for liters.")


def display_records(records):
    """Display all saved household records."""
    if records:
        display_summary(records)
    else:
        print("\nNo records entered.")


def display_summary(records):
    """Format and output the processed water usage data."""
    print("\n--- Community Resource Summary Report ---")
    print(f"{'Household':<20} | {'Liters':<10} | {'Status':<10}")
    print("-" * 40)

    for household_name, usage, status in records:
        print(f"{household_name:<20} | {usage:<10.2f} | {status:<10}")


def main():
    """Run the Community Data Processing System."""
    records = []

    print("\nWELCOME TO THE COMMUNITY DATA PROCESSING SYSTEM (TERMINAL-BASED)")

    while True:
        choice = get_menu_choice()

        if choice == "1":
            add_records(records)
        elif choice == "2":
            display_records(records)
        else:
            print("Thank you for using the system. Goodbye!")
            break


if __name__ == "__main__":
    main()