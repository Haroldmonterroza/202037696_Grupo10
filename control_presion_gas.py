"""Control de presion en red de gas natural (transductor XMLP010BC71F).

Autor original: Harold Monterroza Diaz (Tarea 2).
"""

PRESION_MINIMA_BAR = 2.0
PRESION_MAXIMA_NOMINAL_BAR = 4.5
PRESION_CRITICA_BAR = 6.0
MAX_LECTURAS = 10


def simular_presion_gas(presion_bar=1.0, max_lecturas=MAX_LECTURAS):
    """Simula el lazo de control y devuelve los eventos y la presion final."""
    eventos = []
    for _ in range(max_lecturas):
        if presion_bar >= PRESION_CRITICA_BAR:
            eventos.append("CRITICO: Ruptura inminente. Abortar.")
            break
        if presion_bar < PRESION_MINIMA_BAR:
            eventos.append("Accion: Inyectando presion a la red")
            presion_bar += 0.5
        elif presion_bar <= PRESION_MAXIMA_NOMINAL_BAR:
            eventos.append("Accion: Flujo nominal estabilizado")
            presion_bar += 0.1
        else:
            eventos.append("Accion: Purga de emergencia abierta")
            presion_bar -= 0.8
        presion_bar = round(presion_bar, 2)
    return eventos, presion_bar
