# ESCENARIO 4: Codigo Refactorizado
caudal = 17.0           # L/min, valor inicial
ciclos_altos = 0        # lecturas consecutivas por encima de 25
MAX_MUESTRAS = 50       # límite de seguridad
CICLOS_SOSTENIDOS = 3 # Limite de ciclos sostenidos
muestras_tomadas = 0    # conteo real de muestras procesadas
lote_descartado = False

for ciclo in range(MAX_MUESTRAS):
    muestras_tomadas += 1   # cada vuelta = una lectura del flujómetro

    # 1. Seguridad: turbulencia sostenida (prioridad máxima)
    if caudal > 25:
        ciclos_altos += 1
        if ciclos_altos >= CICLOS_SOSTENIDOS:
            print(f"[Muestra {muestras_tomadas}] VALIDACIÓN: Lote descartado por turbulencia")
            lote_descartado = True
            break
    else:
        ciclos_altos = 0

    # 2. Control de caudal
    if caudal < 12:
        print(f"[Muestra {muestras_tomadas}] Abriendo electroválvula ({caudal} L/min)")
        caudal += 1.5
    elif caudal <= 18:
        print(f"[Muestra {muestras_tomadas}] Caudal en zona óptima ({caudal} L/min)")
        caudal +=0.1
    else:
        print(f"[Muestra {muestras_tomadas}] Cerrando compuerta ({caudal} L/min)")
        caudal -= 2.0

    # limpia el error de punto flotante
    caudal = round(caudal, 1)

# 3. Control de muestras máximo
if not lote_descartado:
    if muestras_tomadas >= MAX_MUESTRAS:
        print(f"AVISO: Se alcanzó el máximo de {MAX_MUESTRAS} muestras sin descarte.")
    print(f"Total de muestras tomadas: {muestras_tomadas}")
    print(f"Caudal final: {caudal} L/min")
