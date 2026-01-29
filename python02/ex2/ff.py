class GardenError(Exception):
    """Base class for garden-related errors"""
    pass


class PlantError(GardenError):
    """Error for plant-related problems"""
    pass


class WaterError(GardenError):
    """Error for water-related problems"""
    pass


def check_plant_health(plant_name, is_healthy):
    """Raises PlantError if plant is not healthy"""
    if not is_healthy:
        raise PlantError(f"The {plant_name} plant is wilting!")


def check_water_level(water_amount):
    """Raises WaterError if water level is too low"""
    if water_amount < 10:
        raise WaterError("Not enough water in the tank!")


def test_custom_errors():
    print("=== Custom Garden Errors Demo ===")
    
    # Test 1: PlantError
    print("Testing PlantError...")
    try:
        check_plant_health("tomato", False)
    except PlantError:
        print("Caught PlantError: The tomato plant is wilting!")
    
    # Test 2: WaterError
    print("Testing WaterError...")
    try:
        check_water_level(5)
    except WaterError:
        print("Caught WaterError: Not enough water in the tank!")
    
    # Test 3: Catching all garden errors
    print("Testing catching all garden errors...")
    
    try:
        check_plant_health("tomato", False)
    except GardenError:
        print("Caught a garden error: The tomato plant is wilting!")
    
    try:
        check_water_level(5)
    except GardenError:
        print("Caught a garden error: Not enough water in the tank!")
    
    print("All custom error types work correctly!")


test_custom_errors()