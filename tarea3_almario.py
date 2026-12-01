# Tarea 3
# José Almario
power_sdm = {
    "0x00": {"phase": "L1", "data_format": "Float32", "alarm_threshold": 250},
    "0x02": {"phase": "L2", "data_format": "Float32", "alarm_threshold": 200},
    "0x06": {"phase": "L1", "data_format": "Float32", "alarm_threshold": 100},
    "0x46": {"phase": "System", "data_format": 32, "alarm_threshold": 52}
}
def consulta_telemetria():
    max_intentos = 3
    intentos = 0
    while intentos < max_intentos:
        reg = input("Ingrese dirección hexadecimal (ej. 0x00): ").strip()
        resultado = power_sdm.get(reg)
        if resultado:
            print(f"\n[OK] Registro {reg} encontrado:")
            for k, v in resultado.items():
                print(f" - {k}: {v}")
            break
        else:
            intentos += 1
            print(f"[Advertencia] Registro no hallado. Intentos restantes: {max_intentos - intentos}\n")
    else:
        print("[Error crítico] Límite de consultas excedido. Bloqueo de seguridad activado.")
if __name__ == "__main__":
    consulta_telemetria()
