schedules = {
    "286": {"line": "IG1", "units": 120},
    "295": {"line": "TPS", "units": 48},
    "300": {"line": "DS2", "units": 75},
}

for schedule, details in schedules.items():
    line = details["line"]
    units = details["units"]

    print(f"Schedule {schedule}: {line}, {units} units")