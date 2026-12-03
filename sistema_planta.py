"""Sistema integrado de monitoreo de planta - Grupo 202037696_10.

Reune los modulos de control (Tarea 2) y los mapas de registros
(Tarea 3) de los cuatro integrantes en un solo programa.
"""

from control_caudal_bioetanol import simular_caudal_bioetanol
from control_nivel_tanque import simular_nivel_tanque
from control_presion_gas import simular_presion_gas
from control_temperatura_autoclave import simular_temperatura_autoclave
from registros_bme680 import buscar_registro_bme680
from registros_mpu6050 import buscar_registro_mpu6050
from registros_sdm630 import buscar_registro_sdm630
from registros_tuf2000m import buscar_registro_tuf2000m

LAZOS_DE_CONTROL = [
    ("Presion de gas (bar)", simular_presion_gas),
    ("Nivel de tanque (%)", simular_nivel_tanque),
    ("Caudal de bioetanol (L/min)", simular_caudal_bioetanol),
    ("Temperatura de autoclave (C)", simular_temperatura_autoclave),
]

CONSULTAS_DE_REGISTROS = [
    ("MPU6050", buscar_registro_mpu6050, "0x3B"),
    ("SDM630", buscar_registro_sdm630, "0x46"),
    ("TUF-2000M", buscar_registro_tuf2000m, "caudal"),
    ("BME680", buscar_registro_bme680, "0x61"),
]


def ejecutar_lazos_de_control():
    """Ejecuta cada lazo y muestra su ultimo evento y su valor final."""
    print("=== LAZOS DE CONTROL (Tarea 2) ===")
    for nombre, simular in LAZOS_DE_CONTROL:
        eventos, valor_final = simular()
        print(f"- {nombre}: {len(eventos)} lecturas, valor final "
              f"{valor_final}")
        print(f"  Ultimo evento: {eventos[-1]}")


def ejecutar_consultas_de_registros():
    """Consulta un registro de ejemplo en cada mapa de memoria."""
    print("=== MAPAS DE REGISTROS (Tarea 3) ===")
    for sensor, buscar, entrada in CONSULTAS_DE_REGISTROS:
        print(f"- {sensor} [{entrada}]: {buscar(entrada)}")


def main():
    """Punto de entrada del sistema integrado."""
    ejecutar_lazos_de_control()
    print()
    ejecutar_consultas_de_registros()


if __name__ == "__main__":
    main()
