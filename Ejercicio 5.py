# Autor: Antonio Ruiz López
# pedimos primero el saldo inicial
saldo = float(input("Saldo inicial: "))

# el menú y la opción van dentro del bucle
opcion = 0
while opcion != 4:
    print("\n1. Ingresar  2. Retirar  3. Consultar saldo  4. Salir")
    opcion = int(input("Opción: "))

    if opcion == 1:
        # ingresar: la cantidad debe ser mayor que 0
        cantidad = float(input("Cantidad a ingresar: "))
        if cantidad > 0:
            saldo = saldo + cantidad
            print(f"Has ingresado {cantidad:.2f} €")
        else:
            print("Error: la cantidad debe ser mayor que 0.")
    elif opcion == 2:
        # retirar: no se puede retirar más que el saldo
        cantidad = float(input("Cantidad a retirar: "))
        if cantidad <= 0:
            print("Error: la cantidad debe ser mayor que 0.")
        elif cantidad > saldo:
            print("Error: saldo insuficiente.")
        else:
            saldo = saldo - cantidad
            print(f"Has retirado {cantidad:.2f} €")
    elif opcion == 3:
        # consultar el saldo actual
        print(f"Saldo actual: {saldo:.2f} €")
    elif opcion == 4:
        # salir del cajero
        print("Gracias por usar el cajero.")
        break
    else:
        print("Opción no válida.")