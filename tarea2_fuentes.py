#Python
# ESCENARIO 1: Copie exactamente este bloque para auditar
temperatura = int(input("ingresa la temperatura"))
sistema_activo = True
muestreo = 0
max_muestreo = 5
while sistema_activo and muestreo < max_muestreo:
    print(f"\n-- Muestreo {muestreo +1} -- Temperatura actual: {temperatura}°C--")
    if temperatura > 130:
        print("ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False
    elif temperatura > 121:
        print("Estado: Enfriamiento activo")
        temperatura -= 3
    elif temperatura >= 115 and temperatura <= 121:
        print("Estado: Fase estable ")
        temperatura += 1
    else:
        print("Estado:calentador activo")
        temperatura += 2
    muestreo +=1
if muestreo >= max_muestreo:
    print("muestreo finalizado")
elif not sistema_activo:
    print("muestreo finalizado por alarma critica")
