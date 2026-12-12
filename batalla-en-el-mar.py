import os
import random
from datetime import datetime

TAMANO_TABLERO = 10 #Queda definido para mayor facilidad 
BARQUITOS = [4, 3, 2, 2] #Es el tamaño de los barquitos
ARCHIVO_HISTORIAL = "historial_partidas.txt"


def guardar_resultado_partida(ganador, turnos):
    #Abre el archivo en modo append para agregar el resultado de la partida al historial en la parte final y no borrar partidas anteiores.
    with open(ARCHIVO_HISTORIAL, "a", encoding="utf-8") as archivo:
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
        archivo.write(f"[{fecha}] Ganador: {ganador} | Tablero: 10x10 | Turnos: {turnos}\n")


def ver_historial_partidas():
    print("\n--- HISTORIAL DE PARTIDAS ---")
    #Verifica si el archivo de historial existe antes de intentar leerlo. Si no existe, informa al usuario que no hay partidas guardadas. Si existe, abre el archivo y lee su contenido.
    if not os.path.exists(ARCHIVO_HISTORIAL):
        print("Aun no hay partidas guardadas.")
        return
    #Lee el contenido del archivo 
    with open(ARCHIVO_HISTORIAL, "r", encoding="utf-8") as archivo:
        contenido = archivo.read().strip()
        if not contenido:
            print("El historial esta vacio.")
        else:
            print(contenido)