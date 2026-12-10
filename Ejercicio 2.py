#preguntamos el valor del importe
importe = float(input("Importe de la compra: "))
#preguntamos si es premium y si lo es no tendra gastos de envio
premium = input("¿Es cliente premium? (S/N): ")
#comprobamos que el importe sea mayor a 0, si no lo es obtendremos error
if importe < 0:
    print("Error: el importe no puede ser negativo.")
#si no ha escrito ni S ni N damos error pidiendo que lo introduzca
elif premium != "S" and premium != "N":
    print("Error: responde S o N.")
#si lo demas no se cumple. comprobamos si es premium o si su pedido es mayor o igual a 50, para calcular el envio
else:
    if premium == "S" or importe >= 50:
        envio = 0
#si no es premium y no supera o iguala los 50 euros de envio pagara gastos de envio
    else:
        envio = 4.95

    total = importe + envio
    print("Gastos de envío: ", envio)
    print("Total a pagar: ", total)