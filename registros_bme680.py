"""Mapa de registros del sensor de calidad de aire BME680 (I2C).

Autor original: Mauricio Andres Fuentes Vega (Tarea 3).
"""

REGISTROS_BME680 = {
    "0x60": {"activo": True, "calibracion": 12, "limite": 100},
    "0x61": {"activo": True, "calibracion": 55, "limite": 200},
    "0x62": {"activo": True, "calibracion": 88, "limite": 90},
}


def buscar_registro_bme680(direccion):
    """Busca por direccion; devuelve (direccion, datos)."""
    clave = direccion.strip().lower()
    return clave, REGISTROS_BME680.get(clave)
