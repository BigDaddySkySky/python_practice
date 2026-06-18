schedules = {
    "286": {"line": "IG1", "units": 120},
    "295": {"line": "TPS", "units": 48},
    "300": {"line": "DS2", "units": 75},
}


f_line = input("Enter the line name. ")
f_line = f_line.strip().casefold()

total_units = 0

found = False

for schedule, details in schedules.items():
    line = details["line"].casefold()
    units = details["units"]
    if line == f_line:
        found = True
        total_units = total_units + units
        

if not found:
    print("No schedules found for that line.")
else:
    print(f"Total units for {f_line.upper()}: {total_units}")
