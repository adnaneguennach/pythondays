class Plant:
    def __init__(self, name, height):
        self.name = name
        self.height = height
    
    def grow(self):
        self.height = self.height + 1
        print(f"{self.name} grew 1cm")
    
    def get_info(self):
        print(f"{self.name}: {self.height}cm")


class FloweringPlant(Plant):
    def __init__(self, name, height, flower_color):
        super().__init__(name, height)
        self.flower_color = flower_color
        self.is_blooming = True
    
    def get_info(self):
        if self.is_blooming:
            bloom_status = "blooming"
        else:
            bloom_status = "not blooming"
        print(f"{self.name}: {self.height}cm, {self.flower_color} flowers ({bloom_status})")


class PrizeFlower(FloweringPlant):
    def __init__(self, name, height, flower_color, prize_points):
        super().__init__(name, height, flower_color)
        self.prize_points = prize_points
    
    def get_info(self):
        if self.is_blooming:
            bloom_status = "blooming"
        else:
            bloom_status = "not blooming"
        print(f"{self.name}: {self.height}cm, {self.flower_color} flowers ({bloom_status}), Prize points: {self.prize_points}")


class GardenManager:
    total_gardens = 0
    
    def __init__(self, owner_name):
        self.owner_name = owner_name
        self.plants = []
        self.stats = self.GardenStats()
        GardenManager.total_gardens = GardenManager.total_gardens + 1
    
    class GardenStats:
        def __init__(self):
            self.plants_added = 0
            self.total_growth = 0
            self.regular_count = 0
            self.flowering_count = 0
            self.prize_count = 0
        
        def record_growth(self):
            self.total_growth = self.total_growth + 1
        
        def record_plant_added(self, plant_type):
            self.plants_added = self.plants_added + 1
            if plant_type == "Prize":
                self.prize_count = self.prize_count + 1
            elif plant_type == "Flowering":
                self.flowering_count = self.flowering_count + 1
            else:
                self.regular_count = self.regular_count + 1
    
    def add_plant(self, plant):
        self.plants.append(plant)
        if isinstance(plant, PrizeFlower):
            plant_type = "Prize"
        elif isinstance(plant, FloweringPlant):
            plant_type = "Flowering"
        else:
            plant_type = "Regular"
        self.stats.record_plant_added(plant_type)
        print(f"Added {plant.name} to {self.owner_name}'s garden")
    
    def grow_all_plants(self):
        print(f"{self.owner_name} is helping all plants grow...")
        i = 0
        while i < len(self.plants):
            self.plants[i].grow()
            self.stats.record_growth()
            i = i + 1
    
    def calculate_garden_score(self):
        total = 0
        i = 0
        while i < len(self.plants):
            total = total + self.plants[i].height
            if isinstance(self.plants[i], PrizeFlower):
                total = total + self.plants[i].prize_points
            i = i + 1
        return total
    
    def generate_report(self):
        print(f"\n=== {self.owner_name}'s Garden Report ===")
        print("Plants in garden:")
        i = 0
        while i < len(self.plants):
            print("- ", end="")
            self.plants[i].get_info()
            i = i + 1
        
        print(f"Plants added: {self.stats.plants_added}, Total growth: {self.stats.total_growth}cm")
        print(f"Plant types: {self.stats.regular_count} regular, {self.stats.flowering_count} flowering, {self.stats.prize_count} prize flowers")
    
    @staticmethod
    def validate_height(height):
        if height > 0:
            return True
        else:
            return False
    
    @classmethod
    def create_garden_network(cls, owner_names):
        gardens = []
        i = 0
        while i < len(owner_names):
            gardens.append(cls(owner_names[i]))
            i = i + 1
        return gardens
    
    @classmethod
    def get_total_gardens(cls):
        return cls.total_gardens


print("=== Garden Management System Demo ===")

alice_garden = GardenManager("Alice")

oak = Plant("Oak Tree", 100)
rose = FloweringPlant("Rose", 25, "red")
sunflower = PrizeFlower("Sunflower", 50, "yellow", 10)

alice_garden.add_plant(oak)
alice_garden.add_plant(rose)
alice_garden.add_plant(sunflower)

alice_garden.grow_all_plants()

alice_garden.generate_report()

print(f"Height validation test: {GardenManager.validate_height(25)}")

bob_garden = GardenManager("Bob")
bob_garden.add_plant(Plant("Cactus", 40))
bob_garden.add_plant(FloweringPlant("Daisy", 15, "white"))

print(f"\nGarden scores - Alice: {alice_garden.calculate_garden_score()}, Bob: {bob_garden.calculate_garden_score()}")

print(f"Total gardens managed: {GardenManager.get_total_gardens()}")