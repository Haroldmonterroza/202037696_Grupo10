"""Control de temperatura en autoclave de alimentos (termopar MAX31855).

Autor original: Mauricio Andres Fuentes Vega (Tarea 2).
"""

TEMPERATURA_ESTABLE_MIN_C = 115
TEMPERATURA_ESTABLE_MAX_C = 121
TEMPERATURA_CRITICA_C = 130
MAX_MUESTREOS = 5


def simular_temperatura_autoclave(temperatura_c=110,
                                  max_muestreos=MAX_MUESTREOS):
    """Simula el lazo de control y devuelve los eventos y la temperatura."""
    eventos = []
    for muestra in range(1, max_muestreos + 1):
        if temperatura_c > TEMPERATURA_CRITICA_C:
            eventos.append(
                f"[Muestra {muestra}] ALERTA CRITICA: Parada de emergencia"
            )
            break
        if temperatura_c > TEMPERATURA_ESTABLE_MAX_C:
            eventos.append(f"[Muestra {muestra}] Enfriamiento activo")
            temperatura_c -= 3
        elif temperatura_c >= TEMPERATURA_ESTABLE_MIN_C:
            eventos.append(f"[Muestra {muestra}] Fase estable")
            temperatura_c += 1
        else:
            eventos.append(f"[Muestra {muestra}] Calentador activo")
            temperatura_c += 2
    return eventos, temperatura_c
