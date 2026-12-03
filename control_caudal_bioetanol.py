"""Control de caudal en destiladora de bioetanol (flujometro Promag W 400).

Autor original: Andres Ricardo Diaz (Tarea 2).
"""

CAUDAL_MINIMO_L_MIN = 12.0
CAUDAL_OPTIMO_MAX_L_MIN = 18.0
CAUDAL_TURBULENTO_L_MIN = 25.0
CICLOS_SOSTENIDOS = 3
MAX_MUESTRAS = 50


def simular_caudal_bioetanol(caudal_l_min=17.0, max_muestras=MAX_MUESTRAS):
    """Simula el lazo de control y devuelve los eventos y el caudal final."""
    eventos = []
    ciclos_altos = 0
    for muestra in range(1, max_muestras + 1):
        if caudal_l_min > CAUDAL_TURBULENTO_L_MIN:
            ciclos_altos += 1
            if ciclos_altos >= CICLOS_SOSTENIDOS:
                eventos.append(
                    f"[Muestra {muestra}] VALIDACION: Lote descartado "
                    "por turbulencia"
                )
                break
        else:
            ciclos_altos = 0

        if caudal_l_min < CAUDAL_MINIMO_L_MIN:
            eventos.append(
                f"[Muestra {muestra}] Abriendo electrovalvula "
                f"({caudal_l_min} L/min)"
            )
            caudal_l_min += 1.5
        elif caudal_l_min <= CAUDAL_OPTIMO_MAX_L_MIN:
            eventos.append(
                f"[Muestra {muestra}] Caudal en zona optima "
                f"({caudal_l_min} L/min)"
            )
            caudal_l_min += 0.1
        else:
            eventos.append(
                f"[Muestra {muestra}] Cerrando compuerta "
                f"({caudal_l_min} L/min)"
            )
            caudal_l_min -= 2.0
        caudal_l_min = round(caudal_l_min, 1)
    return eventos, caudal_l_min
