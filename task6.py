schedules = {
    "286": {"line": "IG1", "units": 120},
    "295": {"line": "TPS", "units": 48},
    "300": {"line": "DS2", "units": 75},
}


f_line = input("Enter the line name. ")
f_line = f_line.strip()

found = False

for outer, inner in schedules.items():
    line = inner["line"]
    units = inner["units"]
    if line == f_line:
        found = True
        print(f"Schedule {outer} has {units} units.")

if not found:
    print("No schedule found for that line.")
