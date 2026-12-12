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

def crear_matriz_tableros():
    # Crea una matriz de 10x10 llena de espacios en blanco para representar el tablero
    return [[" " for _ in range(TAMANO_TABLERO)] for _ in range(TAMANO_TABLERO)]


def mostrar_tablero_consola(tablero, titulo, ocultar_barquitos=False):
    print(f"\n=== {titulo} ===")
    # Genera las letras de las columnas (A hasta J) según el tamaño del tablero
    letras = " ".join(chr(ord("A") + col) for col in range(TAMANO_TABLERO))
    print("   " + letras)
    for fila in range(TAMANO_TABLERO):
        etiqueta_fila = f"{fila + 1:2d}"  # Numera las filas del 1 al 10 alineadas
        celdas = []
        for col in range(TAMANO_TABLERO):
            valor = tablero[fila][col]
            # Si ocultar_barquitos es True, esconde las "B" mostrando un espacio vacío
            if ocultar_barquitos and valor == "B":
                celdas.append(" ")
            else:
                celdas.append(valor)
        print(f"{etiqueta_fila} | " + " ".join(celdas))


def evaluar_espacio_barquitos(tablero, fila, col, tamano, horizontal):
    if horizontal:
        # Verifica que el barco no se salga del borde derecho del tablero
        if col + tamano > TAMANO_TABLERO:
            return False
        # Revisa que todas las casillas horizontales estén vacías para no chocar
        for c in range(col, col + tamano):
            if tablero[fila][c] != " ":
                return False
    else:
        # Verifica que el barco no se salga del borde inferior del tablero
        if fila + tamano > TAMANO_TABLERO:
            return False
        # Revisa que todas las casillas verticales estén vacías para no chocar
        for f in range(fila, fila + tamano):
            if tablero[f][col] != " ":
                return False
    return True


def ubicar_barquitos_aleatorios(tablero):
    # Recorre cada tamaño de barco definido en la lista BARQUITOS
    for tamano in BARQUITOS:
        colocado = False
        while not colocado:
            # Elige una fila, columna y orientación (horizontal o vertical) al azar
            fila = random.randint(0, TAMANO_TABLERO - 1)
            col = random.randint(0, TAMANO_TABLERO - 1)
            horizontal = random.choice([True, False])
            # Si el espacio es válido, marca las casillas con "B" y pasa al siguiente barco
            if evaluar_espacio_barquitos(tablero, fila, col, tamano, horizontal):
                if horizontal:
                    for c in range(col, col + tamano):
                        tablero[fila][c] = "B"
                else:
                    for f in range(fila, fila + tamano):
                        tablero[f][col] = "B"
                colocado = True