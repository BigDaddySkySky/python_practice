schedules = {
    "286": {"line": "IG1", "units": 120},
    "295": {"line": "TPS", "units": 48},
    "300": {"line": "DS2", "units": 75},
}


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
