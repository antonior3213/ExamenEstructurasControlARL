# Autor: Antonio Ruiz López
# contraseña correcta y número máximo de intentos
clave = "python2026"
maximo = 3
intentos = 0
acertado = False

# pedimos la contraseña mientras no acierte y queden intentos
while intentos < maximo and not acertado:
    contrasena = input("Contraseña: ")
    intentos = intentos + 1

    if contrasena == clave:
        acertado = True
    elif intentos < maximo:
        # intentos que quedan = máximo - intentos gastados
        print("Contraseña incorrecta. Te quedan", maximo - intentos, "intentos.")
    else:
        print("Contraseña incorrecta.")

# mostramos el resultado
if acertado:
    print("Acceso concedido en", intentos, "intentos.")
else:
    print("Cuenta bloqueada.")