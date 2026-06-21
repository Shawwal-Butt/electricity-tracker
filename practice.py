

import os
import datetime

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
        date_num = today.day
        month_name = months[today.month - 1]

        previous_units = int(input("Enter previous meter reading: "))
        input("Press Enter to continue to current reading...")
        current_units = int(input("Enter current meter reading: "))

        total_units = 200
        units_used = current_units - previous_units
        remaining = total_units - units_used
        rate_per_unit = 50
        bill = units_used * rate_per_unit
        exceeded = units_used - total_units

        if units_used < 0:
            print("Error: Current reading cannot be less than previous reading.")
        else:
            new_entry = {"units": units_used, "bill": bill, "date": date_num, "month": month_name}
            readings.append(new_entry)

            if units_used > 200:
                print("Alert! Your unit limit has been exceeded!")
                print(f"You have used {exceeded} extra units.")
                penalty_bill = round(bill + (bill * 0.10), 2)
                monthly_payment = round(penalty_bill / 6, 2)
                print(f"Bill with 10% penalty: Rs {penalty_bill}")
                print(f"If paid over 6 months: Rs {monthly_payment} per month.")
            elif units_used == 200:
                print("All units have been used. No units remaining.")
                print(f"Expected bill: Rs {bill}")
            else:
                print(f"Units used: {units_used}")
                print(f"Units remaining: {remaining}")
                print(f"Expected bill: Rs {bill}")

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