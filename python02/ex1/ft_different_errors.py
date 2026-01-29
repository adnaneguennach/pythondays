def test_error_types():
    print("=== Garden Error Types Demo ===")
    
    print("Testing ValueError...")
    try:
        plant_count = int("abc")
    except ValueError:
        print("Caught ValueError: invalid literal for int()")
    
    print("Testing ZeroDivisionError...")
    try:
        plants_per_row = 10 / 0
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero")
    
    print("Testing FileNotFoundError...")
    try:
        file = open("missing.txt")
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'")
    
    print("Testing KeyError...")
    try:
        garden_data = {"rose": 25, "tulip": 15}
        height = garden_data["missing\_plant"]
    except KeyError:
        print("Caught KeyError: 'missing\_plant'")
    
    print("Testing multiple errors together...")
    try:
        value = int("xyz")
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues!")
    
    print("All error types tested successfully!")


test_error_types()
