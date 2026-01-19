lap_times = []

print("Enter lap times in seconds, press Enter on an empty line to finish:")

while True:
    lap = input(f"Lap {len(lap_times)+1}: ")
    if lap.strip() == "":  # end the lap to stop
        break
    try:
        lap_time = float(lap)
        lap_times.append(lap_time)
    except ValueError:
        print("Please enter a valid number!") # error msg

if lap_times:  # make sure there's data
    average = sum(lap_times) / len(lap_times)
    fastest = min(lap_times)

    print(f"Average lap time: {average:.2f} seconds")
    print(f"Fastest lap time: {fastest:.2f} seconds")
else:
    print("No lap times were entered.")