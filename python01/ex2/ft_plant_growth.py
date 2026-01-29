class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height  # in centimeters
        self.age = age        # in days
    
    def grow(self):
        """Plant grows taller"""
        self.height += 1  # grows 1 cm per day
    
    def age_day(self):
        """Plant ages by one day"""
        self.age += 1
    
    def get_info(self):
        """Returns plant information as a string"""
        return f"{self.name}: {self.height}cm, {self.age} days old"
    
    def display_info(self):
        """Displays plant information"""
        print(self.get_info())


# Create plants
garden = [
    Plant("Rose", 25, 30),
    Plant("Tulip", 15, 20),
    Plant("Daisy", 10, 15)
]

# Track initial heights for growth calculation
initial_heights = {}
for plant in garden:
    initial_heights[plant.name] = plant.height

# Display Day 1
print("=== Day 1 ===")
for plant in garden:
    plant.display_info()

# Simulate 7 days of growth
for day in range(7):
    for plant in garden:
        plant.grow()
        plant.age_day()

print("\n=== Day 7 ===")
for plant in garden:
    plant.display_info()

print()
for plant in garden:
    growth = plant.height - initial_heights[plant.name]
    print(f"Growth this week: +{growth}cm")