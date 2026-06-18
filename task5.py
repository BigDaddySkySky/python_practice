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
    
schedule = get_schedule_number()

if schedule is not None:
    if schedule in schedules:
        # Currently dictionary is "schedule": {dictionary}
        details = schedules[schedule]
        # So now the details variable should hold the schedules separate dictionary
        line = details["line"]
        units = details["units"]
        print(f"Schedule {schedule} is for {line} and has {units} units.")
    else:
        print("Schedule not found.")
