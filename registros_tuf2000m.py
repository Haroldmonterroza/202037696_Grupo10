"""Mapa de registros del medidor ultrasonico de flujo TUF-2000M (Modbus).

Autor original: Andres Ricardo Diaz (Tarea 3).
"""

REGISTROS_TUF2000M = {
    "0x01": {"unidad": "m3/h", "multiplicador": 0.1, "tipo": "Holding"},
    "0x05": {"unidad": "m/s", "multiplicador": 0.01, "tipo": "Input"},
    "0x09": {"unidad": "m3", "multiplicador": 1.0, "tipo": "Holding"},
}

NOMBRES_TUF2000M = {
    "caudal": "0x01",
    "velocidad": "0x05",
    "totalizador": "0x09",
}


def buscar_registro_tuf2000m(entrada):
    """Busca por direccion o por nombre; devuelve (direccion, datos)."""
    texto = entrada.strip().lower()
    clave = NOMBRES_TUF2000M.get(texto, texto)
    return clave, REGISTROS_TUF2000M.get(clave)
