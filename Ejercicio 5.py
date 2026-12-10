ingresar = 0
retirar = 0
consultar = 0
print("1. Ingresar  2. Retirar  3. Consultar saldo  4. Salir")
opcion = input("Ingrese su opcion: ")
while opcion != "Salir":
    if opcion == "Ingresar":
        print("Ingrese cantidad mayor a 0")
        ingresar = float(input("Ingrese la cantidad deseada: "))
        saldo = ingreso + ingresar
        print("Usted ingresó: ", ingresar)
    elif opcion == "Retirar":
        retiro = float(input("Ingrese la cantidad a retirar"))
        saldo = saldo - reitiro
        print("Usted a retirado: ", retiro)