"""Mapa de registros del acelerometro MPU6050 (protocolo I2C).

Autor original: Harold Monterroza Diaz (Tarea 3).
Fuente: InvenSense (2012), Register Map and Descriptions, Rev. 4.0.
"""

REGISTROS_MPU6050 = {
    "0x3B": {"nombre": "ACCEL_XOUT_H", "mascara_bits": 0xFF,
             "frecuencia_hz": 1000},
    "0x3D": {"nombre": "ACCEL_YOUT_H", "mascara_bits": 0xFF,
             "frecuencia_hz": 1000},
    "0x6B": {"nombre": "PWR_MGMT_1", "mascara_bits": 0x40,
             "frecuencia_hz": 100},
}


def normalizar_direccion(texto):
    """Convierte '3b', '0X3B' o '0x3b' al formato de clave '0x3B'."""
    limpio = texto.strip().lower().removeprefix("0x")
    if not limpio or len(limpio) > 2:
        return None
    try:
        return f"0x{int(limpio, 16):02X}"
    except ValueError:
        return None


def buscar_registro_mpu6050(entrada):
    """Busca por direccion o por nombre; devuelve (direccion, datos)."""
    clave = normalizar_direccion(entrada)
    if clave in REGISTROS_MPU6050:
        return clave, REGISTROS_MPU6050[clave]
    for direccion, datos in REGISTROS_MPU6050.items():
        if datos["nombre"] == entrada.strip().upper():
            return direccion, datos
    return None, None
