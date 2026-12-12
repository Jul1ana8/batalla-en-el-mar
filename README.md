# BATALLA EN EL MAR

## Integrantes
- Daniel Steven Quiroga Mendoza — [daquirogam@unal.edu.co]
- Juliana Rodriguez Moreno — [julrodriguezm@unal.edu.co]
- Javier Matias Tovar Lopez — [jtovarlo@unal.edu.co]

## Descripción general
Es un juego de estrategia por turnos en consola entre dos jugadores,en un formato de tableros matriciales de 10x10 (filas de 1 a 10 y columnas de A a J). Cada jugador cuenta con su flota de barquitos (`4, 3, 2, 2`) distribuidos en el tablero, para después disparar usando coordenadas (`A1`, `J10`, etc.) intentando dejar en 0 las casillas vivas del oponente, al final de cada partida  el código guarda los resultados en `historial_partidas.txt`.

## Funcionalidades principales
- Menú interactivo en consola para jugar una partida de 2 jugadores, consultar las instrucciones, revisar el historial de partidas o salir.
- Creación y visualización de matrices 10x10 para los barquitos y disparos, con pausa/limpieza entre turnos para mantener la privacidad de cada jugador.
- Ubicación aleatoria de barquitos validando límites del tablero y evitando que se intercepten.
- Combate por turnos con validación de coordenadas y casillas repetidas, registro de impactos (`X`) y agua (`O`), y detección de victoria.
- Funciones recursivas (`puntos_vivos_barquitos` y `calcular_puntaje`).
- Lectura y escritura en `historial_partidas.txt` para almacenar y consultar el registro de partidas.

## Declaración de uso de Inteligencia Artificial
Se utilizó la herramienta de IA (Gemini) como apoyo para la estructuración, generación y revisión de la propuesta y el código del proyecto. Todo el contenido fue revisado y adaptado por el equipo de trabajo.