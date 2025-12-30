import psutil

battery = psutil.sensors_battery()
if battery is None:
    print("No battery detected")
elif battery.power_plugged:
    print("Laptop is plugged in")
else:
    print("Running on battery")
