def ft_plant_age():
    a = int(input("Enter plant age in day: "))
    if a > 60: 
        print(f"Plant is ready to harvest!")
    else: 
        print(f"Plant needs more time to grow.")