def ft_seed_inventory(seed_type: str, quantity: int, unit: str) ->None:
    s = seed_type
    allowed = ["packets", "grams", "area"]
    q = quantity
    if unit not in allowed:
        print(f"Uknown unit type")
        return
    else: 
        if unit == allowed[0]:
            unit = f"{quantity} {allowed[0]} available"
        elif unit == allowed[2]:
            unit = f"covers {quantity} square metters"
        elif unit == allowed[1]:
            unit = f"{quantity} {allowed[1]} total"

    print(f"{s.capitalize()} seeds: {unit}")