from espresso import Espresso
from latte import Latte

def main():
    while True:
        print("\nBienvenido a la máquina de café virtual!")
        print("Seleccione una opción:")
        print("1. Espresso")
        print("2. Latte")
        print("3. Salir")

        choice = input("Digite su elección (1, 2, o 3): ")

        if choice == "1":
            espresso_name = "Espresso"
            espresso_price = 2.50

            espresso_roast = input("¿Qué tan tostado le gustaría el café? (light, medium, dark): ")
            number_of_shots = int(input("¿Cuántos shots desea? (Número por favor): "))

            espresso1 = Espresso(espresso_name, espresso_roast, espresso_price, number_of_shots)
            espresso1.grind_beans()
            espresso1.brew_coffee()
            espresso1.print_info()
            espresso1.print_espresso_details()

        elif choice == "2":
            latte_name = "Latte"
            latte_price = 3.50

            latte_roast = input("¿Qué tan tostado le gustaría el café? (light, medium, dark): ")
            milk_type = input("¿Qué tipo de leche le gustaría? (entera, descremada, almendra, avena): ")
            syrup_wanted = input("¿Le gustaría endulzante? (yes/no): ")

            syrup_flavor = "no"
            if syrup_wanted.lower() == "yes":
                syrup_flavor = input("¿Qué sabor le gustaría? (vainilla, caramelo, avellana): ")

            latte1 = Latte(latte_name, latte_roast, latte_price, milk_type, syrup_flavor)
            latte1.grind_beans()
            latte1.brew_coffee()
            latte1.print_info()
            latte1.print_latte_details()

        elif choice == "3":
            print("Gracias por usar la máquina de café virtual!")
            break

        else:
            print("Opción inválida. Por favor ingrese 1, 2 o 3.")


if __name__ == "__main__":
    main()