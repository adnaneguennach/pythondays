def check_temperature(temp_str):
    try:
        temp = int(temp_str)
        
        if temp < 0:
            print(f"Error: {temp}°C is too cold for plants (min 0°C)")
            return None
        elif temp > 40:
            print(f"Error: {temp}°C is too hot for plants (max 40°C)")
            return None
        else:
            print(f"Temperature {temp}°C is perfect for plants!")
            return temp
        
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number")
        return None


def test_temperature_input():
    print("=== Garden Temperature Checker ===")
    
    test_cases = ["25", "abc", "100", "-50"]
    
    for test in test_cases:
        print(f"Testing temperature: {test}")
        check_temperature(test)
    
    print("All tests completed - program didn't crash!")


test_temperature_input()