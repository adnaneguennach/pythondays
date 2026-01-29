class Plant:
    def __init__ (self, a:str, b:int, c:int):
        self.name = a
        self.age = b
        self.height = c
    
    def print(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")

print("=== Garden Plant Registry ===")
p1 = Plant("Rose", 25, 30)
p1.print()
p2 = Plant("Sunflower", 80, 45)
p2.print()
p3 = Plant("Cactus", 15, 120)
p3.print()