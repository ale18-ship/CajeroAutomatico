# cajero.py
# Proyecto Cajero Automático en Python

def main():
    print("Bienvenido al nuevo Cajero Automático")

def main():
    opcion = 0
    while opcion != 4:
        print("\n=== Simulador Cajero Automático ===")
        print("1. Consultar saldo")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Opción inválida. Intente de nuevo.")
            continue

        if opcion == 1:
            print("Saldo (a implementar)")
        elif opcion == 2:
            print("Depósito (a implementar)")
        elif opcion == 3:
            print("Retiro (a implementar)")
        elif opcion == 4:
            print("Gracias por usar el cajero.")
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
