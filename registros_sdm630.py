"""Mapa de registros del analizador de red Eastron SDM630 (Modbus).

Autor original: Jose Luis Almario Solano (Tarea 3).
"""

REGISTROS_SDM630 = {
    "0x00": {"fase": "L1", "formato": "Float32", "umbral_alarma": 250},
    "0x02": {"fase": "L2", "formato": "Float32", "umbral_alarma": 200},
    "0x06": {"fase": "L1", "formato": "Float32", "umbral_alarma": 100},
    "0x46": {"fase": "Sistema", "formato": "Float32", "umbral_alarma": 52},
}


def buscar_registro_sdm630(direccion):
    """Busca por direccion; devuelve (direccion, datos)."""
    clave = direccion.strip().lower()
    return clave, REGISTROS_SDM630.get(clave)
