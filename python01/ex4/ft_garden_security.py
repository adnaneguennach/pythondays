class Plant:
    def __init__(self, name, height, age):
        self.__name = name 
        self.__height = 0
        self.__age = 0
        print(f"Plant created: {name}")
        self.set_height(height)
        self.set_age(age)
    
    def set_height(self, x):
        if x < 0:
            print(f"Invalid operation attempted: height {x}cm [REJECTED]")
            print("Security: Negative height rejected")
            return
        self.__height = x
        print(f"Height updated: {x}cm [OK]")
    
    def get_height(self):
        return self.__height
    
    def set_age(self, x):
        if x < 0:
            print(f"Invalid operation attempted: age {x} days [REJECTED]")
            return
        self.__age = x
        print(f"Age updated: {x} days [OK]")
    
    def get_age(self):
        return self.__age
    
    def get_name(self):
        return self.__name
    
    def display_info(self):
        print(f"Current plant: {self.__name} ({self.__height}cm, {self.__age} days)")


print("=== Garden Security System ===")

rose = Plant("Rose", 25, 30)

rose.set_height(-5)

rose.display_info()