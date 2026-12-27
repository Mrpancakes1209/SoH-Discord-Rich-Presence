import time
import psutil
from pypresence import Presence

# Pega aquí el Application ID de tu app en Discord Developer Portal
CLIENT_ID = "1586511721059852480"
NOMBRE_IMAGEN = "soh_logo"

def soh_esta_abierto():
    for proceso in psutil.process_iter(['name']):
        if proceso.info['name'] and proceso.info['name'].lower() == 'soh.exe':
            return True
    return False

rpc = None
inicio_tiempo = None

print("Esperando a que abras Ship of Harkinian (soh.exe)...")

while True:
    if soh_esta_abierto():
        if rpc is None:
            try:
                rpc = Presence(CLIENT_ID)
                rpc.connect()
                inicio_tiempo = int(time.time())
                rpc.update(
                    details="The Legend of Zelda: Ocarina of Time",
                    large_image=NOMBRE_IMAGEN,
                    large_text="Ship of Harkinian",
                    start=inicio_tiempo
                )
                print("¡Conectado a Discord! Mostrando actividad.")
            except Exception:
                rpc = None
    else:
        if rpc is not None:
            try:
                rpc.close()
                print("Ship of Harkinian cerrado.")
            except Exception:
                pass
            rpc = None
            inicio_tiempo = None

    time.sleep(5)
