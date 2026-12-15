# Autor: Antonio Ruiz López

# pedimos los km recorridos
km = float(input("Kilómetros recorridos: "))
# pedimos los litros consumidos
litros = float(input("Litros consumidos: "))
# pedimos el coste del litro
precio = float(input("Precio del litro (€): "))

# calculamos cuántos litros se consumen cada 100 km
consumo = litros / km * 100
# calculamos el coste total del combustible
coste = litros * precio

# mostramos los resultados con 2 decimales
print(f"Consumo: {consumo:.2f} litros cada 100 km")
print(f"Coste del viaje: {coste:.2f} €")