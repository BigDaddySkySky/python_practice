# Task 1
# Should ask the user for a schedule number
# Should remove any spaces
# If nothing is input, print: (Hint here with the word if)
# "No schedule entered."
# Otherwise print: (Oh look, a standard if else)
# "Looking up schedule <number>..."

sch_number = input("Please enter the schedule number. ")

sch_number = sch_number.strip()

if sch_number == "":
    print("No schedule entered.")
elif len(sch_number) != 9:
    print("Invalid schedule number")
else:
    print(f"Looking up schedule number {sch_number}...")