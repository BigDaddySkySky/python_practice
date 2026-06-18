# Task 2
# Ask the user for a schedule number.
# Remove extra spaces from the input.
# If they typed nothing, print:
# "No schedule entered."
# If the schedule contains anything other than numbers, print:
# "Schedule must contain only numbers."
# Otherwise print:
# "Looking up schedule <number>..."

sch_number = input("Please enter the schedule number. ")

sch_number = sch_number.strip()

if sch_number == "":
    print("No schedule entered.")
elif sch_number.isdigit() == False:
    print("Schedule must contain only numbers.")
else:
    print(f"Looking up schedule {sch_number}...")