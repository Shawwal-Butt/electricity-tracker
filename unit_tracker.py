 


import os

readings = [] 

while True:
    os.system('cls')
    print("--- Unit Tracker ---")
    print("1. Add Reading")
    print("2. Show History")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":      ###############
        current_units = int(input("Enter units: "))
        total_units = 200
        rate_per_unit = 50
        bill = current_units * rate_per_unit
        remaining = total_units - current_units
        exceeded = current_units - total_units
          

        if current_units < 0:

            print("Units cannot be negative.")
        else:
         readings.append(current_units)
         print(f"Saved: {readings}")
        if current_units > 200:

            print("Alert! Units limit has been crossed!")
            print(f"You have used extra {exceeded} units")
            print(f"Expected bill could be Rs {bill}")
        elif current_units == 200:

            print("There is no unit remain")
            print(f"Expected bill could be Rs {bill}")
        else:
            print(f"There are still units")
            print(f"Remaining units are {remaining}")
            print(f"Expected bill could be Rs {bill}")
        input("Enter dabao jari rakhne ke liye...")


    elif choice == "3":
        print("Khuda Hafiz!")
        break

    else:
        print("Galat option!")
        input("Enter dabao jari rakhne ke liye...")
    