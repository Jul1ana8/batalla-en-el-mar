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
    print("     " + letras)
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


def puntos_vivos_barquitos(tablero, fila=0, col=0):
    if fila >= TAMANO_TABLERO:
        return 0
    if col >= TAMANO_TABLERO:
        return puntos_vivos_barquitos(tablero, fila + 1, 0)

    actual = 1 if tablero[fila][col] == "B" else 0
    return actual + puntos_vivos_barquitos(tablero, fila, col + 1)


def jugar_partida():
    tablero_j1 = crear_matriz_tableros()
    tablero_j2 = crear_matriz_tableros()
    ataques_j1 = crear_matriz_tableros()
    ataques_j2 = crear_matriz_tableros()

    ubicar_barquitos_aleatorios(tablero_j1)
    ubicar_barquitos_aleatorios(tablero_j2)

    print("\nTablero 10x10 listo para Jugador 1 y Jugador 2.")
    mostrar_tablero_consola(tablero_j1, "FLOTA JUGADOR 1", ocultar_barquitos=False)
    input("Jugador 1, revisa tu flota y presiona Enter para continuar...")
    print("\n" * 25)

    mostrar_tablero_consola(tablero_j2, "FLOTA JUGADOR 2", ocultar_barquitos=False)
    input("Jugador 2, revisa tu flota y presiona Enter para iniciar el combate...")
    print("\n" * 25)

    turno = 1
    while True:
        if turno % 2 == 1:
            jugador_actual = "Jugador 1"
            tablero_enemigo = tablero_j2
            tablero_ataque = ataques_j1
        else:
            jugador_actual = "Jugador 2"
            tablero_enemigo = tablero_j1
            tablero_ataque = ataques_j2

        print(f"\n--- TURNO {turno}: {jugador_actual} ---")
        mostrar_tablero_consola(tablero_ataque, f"DISPAROS DE {jugador_actual}", ocultar_barquitos=False)

        while True:
            coord = input("Ingresa coordenada (ej. A5 o J10): ").strip().upper()
            if len(coord) < 2:
                print("Coordenada invalida. Usa letra A-J y numero 1-10.")
                continue

            letra = coord[0]
            parte_numero = coord[1:]
            if letra < "A" or letra > "J" or not parte_numero.isdigit():
                print("Coordenada invalida. Usa letra A-J y numero 1-10.")
                continue

            col = ord(letra) - ord("A")
            fila = int(parte_numero) - 1
            if fila < 0 or fila >= TAMANO_TABLERO:
                print("Numero fuera de rango (1 a 10).")
                continue

            if tablero_ataque[fila][col] != " ":
                print("Ya disparaste en esa casilla. Intenta otra.")
                continue

            break

        if tablero_enemigo[fila][col] == "B":
            tablero_enemigo[fila][col] = "X"
            tablero_ataque[fila][col] = "X"
            print("¡IMPACTO!")
        else:
            tablero_ataque[fila][col] = "O"
            print("Agua.")

        if puntos_vivos_barquitos(tablero_enemigo) == 0:
            print(f"\n¡Felicidades {jugador_actual}! Hundiste toda la flota enemiga.")
            guardar_resultado_partida(jugador_actual, turno)
            break

        input("Presiona Enter para pasar el turno y ocultar la pantalla...")
        print("\n" * 25)
        turno += 1


def menu_principal():
    while True:
        print("\n=== BATALLA EN EL MAR (10x10 - 2 JUGADORES) ===")
        print("1. Jugar partida")
        print("2. Ver instrucciones")
        print("3. Ver historial de partidas")
        print("4. Salir")
        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            jugar_partida()
        elif opcion == "2":
            print("\n--- INSTRUCCIONES ---")
            print("- Tablero fijo de 10x10 (columnas A-J, filas 1-10).")
            print("- Cada jugador tiene barquitos de tamanos: 4, 3, 2 y 2.")
            print("- Por turnos ingresan coordenadas como B4 o J10.")
            print("- 'X' es impacto, 'O' es agua. Gana quien deje en 0 los puntos vivos del rival.")
        elif opcion == "3":
            ver_historial_partidas()
        elif opcion == "4":
            print("Saliendo del juego. ¡Hasta luego!")
            break
        else:
            print("Opcion no valida. Intenta de nuevo.")


if __name__ == "__main__":
    menu_principal()