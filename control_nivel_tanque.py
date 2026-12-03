"""Control de nivel de tanque (sensor ultrasonico Microsonic mic+/pico+).

Autor original: Jose Luis Almario Solano (Tarea 2).
"""

NIVEL_MINIMO_PCT = 0
NIVEL_MAXIMO_PCT = 100
NIVEL_BAJO_PCT = 15
NIVEL_ALTO_PCT = 85
MAX_MUESTREOS = 50


def simular_nivel_tanque(nivel_pct=10, max_muestreos=MAX_MUESTREOS):
    """Simula el lazo de control y devuelve los eventos y el nivel final."""
    eventos = []
    for muestra in range(1, max_muestreos + 1):
        if nivel_pct <= NIVEL_MINIMO_PCT or nivel_pct >= NIVEL_MAXIMO_PCT:
            eventos.append(
                f"[Muestra {muestra}] ERROR: Falla de lectura del sensor "
                f"(Nivel: {nivel_pct} %)"
            )
            break
        if nivel_pct < NIVEL_BAJO_PCT:
            eventos.append(
                f"[Muestra {muestra}] Bomba encendida - Nivel bajo "
                f"({nivel_pct} %)"
            )
            nivel_pct += 5
        elif nivel_pct <= NIVEL_ALTO_PCT:
            eventos.append(
                f"[Muestra {muestra}] Operacion hidraulica normal "
                f"({nivel_pct} %)"
            )
            nivel_pct += 2
        else:
            eventos.append(
                f"[Muestra {muestra}] Bomba apagada - Tanque lleno "
                f"({nivel_pct} %)"
            )
            nivel_pct -= 4
    return eventos, nivel_pct
