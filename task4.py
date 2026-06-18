schedules = {
    "286": "IG1",
    "295": "TPS",
    "300": "DS2",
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
        line = schedules[schedule]
        print(f"Schedule {schedule} is for {line}.")
    else:
        print("No schedule found.")