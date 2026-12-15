# Autor: Antonio Ruiz López


# preguntamos el importe y repetimos mientras sea negativo
importe = float(input("Importe de la compra: "))
while importe < 0:
    print("Error: el importe no puede ser negativo.")
    importe = float(input("Importe de la compra: "))

# preguntamos si es premium (admite s minúscula) y repetimos mientras no sea S ni N
premium = input("¿Es cliente premium? (S/N): ").upper()
while premium != "S" and premium != "N":
    print("Error: responde S o N.")
    premium = input("¿Es cliente premium? (S/N): ").upper()

# envío gratis si es premium o el importe es 50 o más
if premium == "S" or importe >= 50:
    envio = 0
else:
    envio = 4.95

# calculamos y mostramos con 2 decimales
total = importe + envio
print(f"Gastos de envío: {envio:.2f} €")
print(f"Total a pagar: {total:.2f} €")