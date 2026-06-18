# Ask the user for a schedule number.
# Remove extra spaces.
# If blank, print "No schedule entered." and return None.
# If non-numeric, print "Schedule must contain only numbers." and return None.
# If valid, return the cleaned schedule number.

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
    print(f"Looking up schedule {schedule}...")