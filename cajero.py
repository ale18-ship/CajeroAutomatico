# cajero.py
# Proyecto Cajero Automático en Python

def main():
    print("Bienvenido al nuevo Cajero Automático")

def validar_pin():
    PIN_CORRECTO = "1234"
    intentos = 0
    while intentos < 3:
        pin_ingresado = input("Ingrese su PIN: ")
        if pin_ingresado == PIN_CORRECTO:
            print("PIN correcto. Bienvenido al cajero.")
            return True
        else:
            intentos += 1
            print(f"PIN incorrecto. Intentos restantes: {3 - intentos}")
    print("Ha excedido el número de intentos. Acceso denegado.")
    return False


def main():
    if not validar_pin():
        return 

    saldo = 0.0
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
            print(f"Saldo actual: ${saldo:.2f}")
        elif opcion == 2:
            try:
                deposito = float(input("Ingrese el monto a depositar: "))
                if deposito > 0:
                    saldo = saldo + deposito
                    print(f"Depósito exitoso. Nuevo saldo: ${saldo:.2f}")
                else:
                    print("Monto inválido.")
            except ValueError:
                print("Entrada inválida.")
        elif opcion == 3:
            try:
                retiro = float(input("Ingrese el monto a retirar: "))
                if 0 < retiro <= saldo:
                    saldo = saldo - retiro
                    print(f"Retiro exitoso. Nuevo saldo: ${saldo:.2f}")
                else:
                    print("Monto inválido o saldo insuficiente.")
            except ValueError:
                print("Entrada inválida.")
        elif opcion == 4:
            print("Gracias por usar el cajero.")
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
