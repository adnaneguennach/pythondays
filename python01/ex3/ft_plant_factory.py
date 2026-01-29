class Plant:
    def __init__(self, name, height, age):
        """Plants with default starting values for quick creation"""
        self.name = name
        self.height = height
        self.age = age
    
    def get_info(self):
        return f"Created: {self.name} ({self.height}cm, {self.age} days)"
    
    def display_info(self):
        print(self.get_info())


garden = [
    Plant("Rose", 25, 30),
    Plant("Oak", 200, 365),
    Plant("Cactus", 5, 90),
    Plant("Sunflower", 80, 45),
    Plant("Fern", 15, 35),
]

print("=== Garden Center Inventory ===\n")
for plant in garden:
    plant.display_info()