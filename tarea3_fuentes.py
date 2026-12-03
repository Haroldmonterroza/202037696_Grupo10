# Autor: Mauricio_Fuentes
#Python
#ESCENARIO 1: Copie exactamente este bloque para auditar

mapa_bme680 = {  "0x60": {"status": True, "calib_val": 12, "limit": 100},

                 "0x61": {"status": True, "calib_val": 55 ,"limit": 200},

                 "0x62": {"status": True, "calib_val": 88, "limit": 90 }
                 }

contador=0

while contador <3:
        direccion = input("ingresar dirreccion exadecimal")

        registro = mapa_bme680.get(direccion)

        if registro:
                print("1.","estado",registro.get("status"))
                print("2.","calibracion",registro.get("calib_val"))
                print("3.","limite",registro.get("limit"))

        else: print("direccion no encontrado")

        contador += 1

print("fin")
