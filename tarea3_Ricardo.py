modbus_tuf = {
    "0x01": {"unit": "m3/h", "multiplier": 0.1, "modbus_type": "Holding"},
    "0x05": {"unit": "m/s", "multiplier": 0.01, "modbus_type": "Input"},
    "0x09": {"unit": "m3", "multiplier": 1.0, "modbus_type": "Holding"},
}
nombres = {"caudal": "0x01", "velocidad": "0x05", "totalizador": "0x09"}
MAX_CONSULTAS = 20
MAX_ERRORES = 3
consultas = 0
errores = 0
while consultas < MAX_CONSULTAS and errores < MAX_ERRORES:
  entrada = input(f"[{consultas + 1}/{MAX_CONSULTAS}] Ingrese una dirección o nombre (salir para terminar): ").strip().lower()
  if entrada == "salir":
        break
  consultas += 1
  clave = nombres.get(entrada, entrada)
  registro = modbus_tuf.get(clave)
  if registro is None:
        errores += 1
        print(f" Registro no encontrado. Errores: {errores}/{MAX_ERRORES}\n")
  else:
        errores = 0
        print(f" Registro     : {clave}")
        print(f" unit       : {registro.get('unit')}")
        print(f" multiplier : {registro.get('multiplier')}")
        print(f" modbus_type : {registro.get('modbus_type')}\n")
else:
  if errores >= MAX_ERRORES:
        print("Se alcanzo el limite de errores seguidos. Programa detenido.")
  else:
        print("Se alcanzo el limite de 10 consultas. Programa detenido.")
