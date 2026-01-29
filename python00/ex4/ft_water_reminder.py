def ft_water_reminder():
    a = int(input("Days since last watering: "))
    if a > 2:
        print(f"Water the plants!")
    else: 
        print(f"Plants are fine")