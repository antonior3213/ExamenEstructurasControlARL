suma = 0
bajo_cero = 0

for dia in range(1, 8):
    temp = float(input(f"Temperatura del día {dia}: "))
    suma += temp

    if dia == 1 or temp > maxima:
        maxima = temp
        dia_maxima = dia

    if temp < 0:
        bajo_cero += 1

media = suma / 7

print(f"Temperatura media: {media:.2f} ºC")
print(f"Máxima: {maxima} ºC el día {dia_maxima}")
print(f"Días bajo cero: {bajo_cero}")

if media < 10:
    print("Semana fría")
elif media < 25:
    print("Semana templada")
else:
    print("Semana calurosa")