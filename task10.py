schedules = {
    "286": {"line": "IG1", "units": 120},
    "295": {"line": "TPS", "units": 48},
    "300": {"line": "DS2", "units": 75},
}

def get_schedule_number():
    schedule_number = input("Please enter the schedule number. ")

    schedule_number = schedule_number.strip()

    if not schedule_number:
        print("No schedule entered.")
        return None
    elif not schedule_number.isdigit():
        print("Schedule must contain only numbers.")
        return None
    else:
        return schedule_number

print("1. Look up schedule by number")
print("2. Search schedules by line")
print("3. Print all schedules")
print("4. Exit")

user_input = input("Please select an option. ")

if user_input == "1":
    schedule = get_schedule_number
    if schedule is not None:
        if schedule in schedules:
            details = schedules[schedule]
            line = details["line"]
            units = details["units"]
            print(f"Schedule {schedule} is for {line} and has {units} units.")
        else:
            print("Schedule not found.")

elif user_input == "2":
    f_line = input("Enter the line name. ")
    f_line = f_line.strip()


    found = False

    for schedule, details in schedules.items():
        line = details["line"]
        units = details["units"]
        if line.casefold() == f_line.casefold():
            found = True
            print(f"Schedule {schedule} has {units} units.")

    if not found:
        print("No schedules found for that line.")

elif user_input == "3":
    for schedule, details in schedules.items():
    line = details["line"]
    units = details["units"]

    print(f"Schedule {schedule}: {line}, {units} units")

elif user_input == "4":
    print("Goodbye.")

else:
    print("Invalid choice")