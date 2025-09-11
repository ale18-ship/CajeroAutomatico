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
    historial = []

    while opcion != 4:
        print("\n" + "="*30)
        print("=== Simulador Cajero Automático ===")
        print("="*30)
        print("1. Consultar saldo y historial")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Salir")
        print("="*30)

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("❌ Opción inválida. Debe ingresar un número del 1 al 4.")
            continue

        if opcion == 1:
            print(f"💰 Saldo actual: ${saldo:.2f}")
            if historial:
                print("📜 Historial de transacciones:")
                for mov in historial:
                    print(f"- {mov}")
            else:
                print("📜 No hay transacciones realizadas aún.")
        elif opcion == 2:
            try:
                deposito = float(input("Ingrese el monto a depositar: "))
                if deposito <= 0:
                    print("❌ Monto inválido. Debe ser mayor que cero.")
                else:
                    saldo += deposito
                    historial.append(f"Depósito: +${deposito:.2f}")
                    print(f"✅ Depósito exitoso. Nuevo saldo: ${saldo:.2f}")
            except ValueError:
                print("❌ Entrada inválida. Debe ingresar un número.")
        elif opcion == 3:
            try:
                retiro = float(input("Ingrese el monto a retirar: "))
                if retiro <= 0:
                    print("❌ Monto inválido. Debe ser mayor que cero.")
                elif retiro > saldo:
                    print("❌ Saldo insuficiente.")
                else:
                    saldo -= retiro
                    historial.append(f"Retiro: -${retiro:.2f}")
                    print(f"✅ Retiro exitoso. Nuevo saldo: ${saldo:.2f}")
            except ValueError:
                print("❌ Entrada inválida. Debe ingresar un número.")
        elif opcion == 4:
            print("👋 Gracias por usar el cajero.")
        else:
            print("❌ Opción inválida. Seleccione entre 1 y 4.")


if __name__ == "__main__":
    main()
