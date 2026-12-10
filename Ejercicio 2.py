#preguntamos el importe y repetimos mientras sea negativo
importe = float(input("Importe de la compra: "))
while importe < 0:
    print("Error: el importe no puede ser negativo.")
    importe = float(input("Importe de la compra: "))

#preguntamos si es premium y repetimos mientras no sea S ni N
premium = input("¿Es cliente premium? (S/N): ")
while premium != "S" and premium != "N":
    print("Error: responde S o N.")
    premium = input("¿Es cliente premium? (S/N): ")

#envio gratis si es premium o el importe es 50 o mas
if premium == "S" or importe >= 50:
    envio = 0
else:
    envio = 4.95

total = importe + envio
print("Gastos de envío: ", envio)
print("Total a pagar: ", total)