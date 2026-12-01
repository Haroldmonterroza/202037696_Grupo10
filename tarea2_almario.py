# SISTEMA DE MONITOREO Y CONTROL DE NIVEL DE TANQUE

# Inicialización de variables del sistema
monitoreo = True
nivel = 10 # Nivel inicial del tanque en %

# Control de ciclos de muestreo (límite para evitar bucles infinitos)
MAX_MUESTROS = 50
muestreo_actual = 0

print("--- Inicio del Monitoreo del Sensor ---")

while monitoreo and muestreo_actual < MAX_MUESTROS:
    muestreo_actual += 1

    # 1. Verificación de límites de seguridad (Falla de lectura o límites críticos)
    if nivel <= 0 or nivel >= 100:
        print(f"[Muestra {muestreo_actual}] ERROR: Falla de lectura del sensor / Límite superado (Nivel: {nivel}%)")
        monitoreo = False
    # 2. Control de llenado (Nivel bajo)
    elif nivel < 15:
        print(f"[Muestra {muestreo_actual}] Control: Bomba encendida - Nivel bajo (Nivel: {nivel}%)")
        nivel += 5
    # 3. Operación normal
    elif 15 <= nivel <= 85:
        print(f"[Muestra {muestreo_actual}] Control: Operación hidráulica normal (Nivel: {nivel}%)")
        nivel += 2
    # 4. Control de vaciado (Zona superior de seguridad / Tanque lleno)
    else:
        print(f"[Muestra {muestreo_actual}] Control: Bomba apagada - Tanque lleno (Nivel: {nivel}%)")
        nivel -= 4

print("--- Fin de la secuencia de muestreo ---")
