from coffee import Coffee

class Espresso(Coffee):
    def __init__(self, name, roast, price, number_of_shots):
        super().__init__(name, roast, price)
        self.number_of_shots = number_of_shots

    def print_espresso_details(self):
        price_total = self.price * self.number_of_shots
        print(f"La cantidad de shots que pidió es de: {self.number_of_shots}.")
        print(f"Cada shot tiene un valor de ${self.price:.2f}. "
              f"Su factura total es de: ${price_total:.2f}")