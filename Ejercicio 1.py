#pedimos los km recorridos
km = float(input("Kilómetros recorridos: "))
#pedimos los litros consumidos
litros = float(input("Litros consumidos: "))
#pedimos el coste del litro
precio = float(input("Precio del litro (€): "))
#calculamos cuantos litros a consumido cada 100km
consumo = litros / km * 100
#calculamos el coste total del combustible
coste = litros * precio

print("Consumo: ", consumo "cada 100 km")
print("Coste del viaje: ", coste )