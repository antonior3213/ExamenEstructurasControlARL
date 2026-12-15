# Autor: Antonio Ruiz López
# contadores y acumulador
suma = 0
bajo_cero = 0

# pedimos la temperatura de cada uno de los 7 días
for dia in range(1, 8):
    temp = float(input(f"Temperatura del día {dia}: "))
    suma += temp

    # guardamos la máxima y el día en que ocurre
    if dia == 1 or temp > maxima:
        maxima = temp
        dia_maxima = dia

    # contamos los días bajo cero
    if temp < 0:
        bajo_cero += 1

# calculamos la media de la semana
media = suma / 7

# mostramos los resultados
print(f"Temperatura media: {media:.2f} ºC")
print(f"Máxima: {maxima} ºC el día {dia_maxima}")
print(f"Días bajo cero: {bajo_cero}")

# clasificamos la semana según la media
if media < 10:
    print("Semana fría")
elif media < 25:
    print("Semana templada")
else:
    print("Semana calurosa")