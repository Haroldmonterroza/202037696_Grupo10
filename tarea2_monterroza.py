# Tarea 2 - Control de presion en red de gas (XMLP010BC71F)
# Autor: Harold Monterroza Diaz

presion = 1.0  # Valor inicial para la simulación
for lectura in range(10):
    if presion >= 6.0:
        print("CRÍTICO: Ruptura inminente. Abortar.")
        break
    if presion < 2.0:
        print("Acción: Inyectando presión a la red")
        presion += 0.5
    elif presion >= 2.0 and presion <= 4.5:
        print("Acción: Flujo nominal estabilizado")
        presion += 0.1
    else:
        print("Acción: Purga de emergencia abierta")
        presion -= 0.8
