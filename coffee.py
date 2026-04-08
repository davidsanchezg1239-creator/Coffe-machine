class Coffee:
    def __init__(self, name, roast, price):
        self.name = name
        self.roast = roast
        self.price = price
        self.caffeine_level_in_mg = 0
        self.set_caffeine_level()

    def set_caffeine_level(self):
        if self.roast == "light":
            self.caffeine_level_in_mg = 50
        elif self.roast == "medium":
            self.caffeine_level_in_mg = 100
        elif self.roast == "dark":
            self.caffeine_level_in_mg = 150
        else:
            self.caffeine_level_in_mg = 0

    def grind_beans(self):
        print(f"\nMoliendo granos para: {self.name}...")

    def brew_coffee(self):
        print(f"Preparando el mejor {self.name}...")

    def print_info(self):
        print(f"\nUsted pidió un {self.name} con un tostado {self.roast}.")
        print(f"El nivel de cafeína de su café es de: {self.caffeine_level_in_mg} mg.")