"""
Tarea 3 - Mapeo de Datasheets a Diccionarios
Curso: Lenguajes Interpretados (202037696) - UNAD
Escenario 2: Sensor MPU6050 (Giroscopio / Acelerómetro, protocolo I2C)

Script de consulta segura sobre el mapa de registros corregido.
Fuente: InvenSense (2013). MPU-6000 and MPU-6050 Register Map and Descriptions, Rev. 4.2.
"""

# ---------------------------------------------------------------
# Diccionario anidado corregido (Paso 3)
# Clave principal: dirección hexadecimal única del registro.
# Sub-claves: register_name (str), bit_mask (hex/int), sampling_rate (int, Hz)
# ---------------------------------------------------------------
registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}

MAX_CONSULTAS = 5  # Control numérico del ciclo de búsqueda


def normalizar_direccion(texto):
    """Convierte entradas como '3b', '0X3B' o '0x3b' al formato de clave '0x3B'.
    Devuelve None si el texto no es un número hexadecimal válido."""
    limpio = texto.strip().lower()
    if limpio.startswith("0x"):
        limpio = limpio[2:]
    if not limpio or len(limpio) > 2:
        return None
    try:
        valor = int(limpio, 16)
    except ValueError:
        return None
    return f"0x{valor:02X}"


def buscar_registro(entrada):
    """Busca por dirección hexadecimal o por nombre de registro usando .get()."""
    # 1) Intento por dirección hexadecimal
    clave = normalizar_direccion(entrada)
    if clave is not None:
        datos = registro_mpu.get(clave)
        if datos is not None:
            return clave, datos

    # 2) Intento por nombre de registro (índice inverso nombre -> dirección)
    indice_nombres = {
        reg.get("register_name", "").upper(): direccion
        for direccion, reg in registro_mpu.items()
    }
    direccion = indice_nombres.get(entrada.strip().upper())
    if direccion is not None:
        return direccion, registro_mpu.get(direccion, {})

    return None, None


def mostrar_registro(direccion, datos):
    print("-" * 46)
    print(f"  Registro encontrado en la dirección {direccion}")
    print("-" * 46)
    print(f"  {'Nombre del registro':<22}: {datos.get('register_name', 'N/D')}")
    mascara = datos.get("bit_mask")
    if isinstance(mascara, int):
        print(f"  {'Máscara de bits':<22}: 0x{mascara:02X} (0b{mascara:08b})")
    else:
        print(f"  {'Máscara de bits':<22}: N/D")
    print(f"  {'Frecuencia de muestreo':<22}: {datos.get('sampling_rate', 'N/D')} Hz")
    print("-" * 46)


def main():
    print("=" * 46)
    print("  CONSULTA DE REGISTROS - SENSOR MPU6050")
    print("=" * 46)
    print("Registros disponibles:")
    for direccion, reg in registro_mpu.items():
        print(f"  {direccion} -> {reg.get('register_name')}")
    print(f"\nPuede realizar hasta {MAX_CONSULTAS} consultas. Escriba 'salir' para terminar.\n")

    consultas = 0
    while consultas < MAX_CONSULTAS:
        entrada = input(f"[{consultas + 1}/{MAX_CONSULTAS}] Dirección hex o nombre de registro: ")
        if entrada.strip().lower() == "salir":
            print("Consulta finalizada por el usuario.")
            break

        consultas += 1
        direccion, datos = buscar_registro(entrada)
        if datos:
            mostrar_registro(direccion, datos)
        else:
            print(f"  [ERROR CONTROLADO] '{entrada}' no corresponde a ningún registro del mapa.")
            print("  Verifique la dirección (ej. 0x3B) o el nombre (ej. PWR_MGMT_1).\n")
    else:
        print(f"\nSe alcanzó el límite de {MAX_CONSULTAS} consultas. Fin del programa.")


if __name__ == "__main__":
    main()
