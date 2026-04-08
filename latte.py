from coffee import Coffee

class Latte(Coffee):
    def __init__(self, name, roast, price, milk_type, syrup_flavor):
        super().__init__(name, roast, price)
        self.milk_type = milk_type
        self.syrup_flavor = syrup_flavor

    def print_latte_details(self):
        print(f"Su latte es con leche {self.milk_type} y sabor a {self.syrup_flavor}.")
        print(f"Su factura total es de: ${self.price:.2f}")