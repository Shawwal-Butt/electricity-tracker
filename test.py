import os
import datetime

def calculate_bill(units):
    if units <= 100:
        fixed    = units * 9.00
        variable = units * 10.54
    else:
        fixed    = 100 * 9.00
        variable = (100 * 10.54) + ((units - 100) * 13.01)
    qta         = round(units * 0.3504, 2)
    phl         = round(units * 0.4300, 2)
    electricity = round(fixed + variable + qta + phl, 2)
    duty        = round(electricity * 0.01034, 2)
    sales_tax   = round(electricity * 0.18220, 2)
    muct        = 20.00
    total       = round(electricity + duty + sales_tax + muct, 2)
    return total, electricity

readings = []

while True:
    os.system('cls')
    print("--- Unit Tracker ---")
    print("1. Add Reading")
    print("2. Show History")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        today = datetime.date.today()
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                  "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        date_num   = today.day
        month_name = months[today.month - 1]

        previous_units = int(input("Enter previous meter reading: "))
        input("Press Enter to continue to current reading...")
        current_units = int(input("Enter current meter reading: "))

        total_units = 200
        units_used  = current_units - previous_units
        remaining   = total_units - units_used
        exceeded    = units_used - total_units
        bill, elec_charges = calculate_bill(units_used)

        if units_used < 0:
            print("Error: Current reading cannot be less than previous reading.")
        else:
            new_entry = {"units": units_used, "bill": bill, "date": date_num, "month": month_name}
            readings.append(new_entry)

            if units_used > 200:
                print("Alert! Your unit limit has been exceeded!")
                print(f"You have used {exceeded} extra units.")
                print("Warning: You will be charged at unprotected rates for the next 6 months!")
            elif units_used == 200:
                print("All units have been used. No units remaining.")
                print(f"Electricity charges:    Rs {elec_charges}")
                print(f"Expected bill (w/ tax): Rs {bill}")
            else:
                print(f"Units used:             {units_used}")
                print(f"Units remaining:        {remaining}")
                print(f"Electricity charges:    Rs {elec_charges}")
                print(f"Expected bill (w/ tax): Rs {bill}")

        input("Press Enter to continue...")

    elif choice == "2":
        if len(readings) == 0:
            print("No reading history found.")
        else:
            print("1. Show All History")
            print("2. Show by Month")
            sub_choice = input("Choose an option: ")

            if sub_choice == "1":
                print("--- Reading History ---")
                for i in range(len(readings)):
                    print(f"Entry {i+1} ({readings[i]['date']}-{readings[i]['month']}): {readings[i]['units']} units used, Rs {readings[i]['bill']}")

            elif sub_choice == "2":
                month_search = input("Enter month name (e.g. Jun, May): ")
                month_search = month_search.capitalize()
                print(f"--- History for {month_search} ---")
                found = False
                for entry in readings:
                    if entry['month'] == month_search:
                        print(f"({entry['date']}-{entry['month']}): {entry['units']} units used, Rs {entry['bill']}")
                        found = True
                if not found:
                    print(f"No readings found for {month_search}.")

        input("Press Enter to continue...")

    elif choice == "3":
        print("Goodbye! Have a good day.")
        break

    else:
        print("Invalid option. Please choose 1, 2, or 3.")
        input("Press Enter to continue...")