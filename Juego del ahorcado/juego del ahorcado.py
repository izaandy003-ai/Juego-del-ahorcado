"""Juego del ahorcado en consola.

El jugador elige una dificultad, el programa escoge una palabra al azar de
ese nivel y muestra una pista. El jugador va ingresando letras hasta adivinar
la palabra completa o hasta agotar los intentos (cuando el muñeco se completa).
Al terminar cada partida se pregunta si quiere jugar de nuevo (si / no).
"""

import random

# Dibujos del ahorcado, de 0 fallos (horca vacía) a 6 fallos (muñeco completo).
# El índice de la lista coincide con la cantidad de fallos del jugador.
# Se usa "\\" porque la barra invertida debe escribirse doble en un texto.
ETAPAS_AHORCADO = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """,
]

# Banco de palabras organizado por dificultad.
# Cada elemento es una tupla (PALABRA, PISTA). Las palabras van en mayúsculas
# y sin tildes, porque el jugador solo puede ingresar letras de la A a la Z.
BANCO_PALABRAS = {
    "facil": [
        ("LOGICA", "Base del razonamiento computacional"),
        ("BUCLE", "Estructura que repite instrucciones"),
        ("DATO", "Unidad mínima de información"),
    ],
    "intermedio": [
        ("ALGORITMO", "Secuencia finita de pasos para resolver un problema"),
        ("VARIABLE", "Espacio con nombre para almacenar un valor"),
        ("FUNCION", "Bloque reutilizable que realiza una tarea"),
    ],
    "dificil": [
        ("ARQUITECTURA", "Diseño estructural de un sistema de software"),
        ("RECURSIVIDAD", "Técnica donde una función se llama a sí misma"),
        ("ENCAPSULAMIENTO", "Ocultar detalles internos y exponer una interfaz"),
    ],
}


def mostrar_titulo(*lineas: str) -> None:
    """Imprime una cantidad variable de líneas (*lineas llega como tupla)."""
    for linea in lineas:
        print(f"=== {linea} ===")


def elegir_palabra(dificultad: str = "intermedio", jugadas: list[str] | None = None) -> tuple[str, str]:
    """Devuelve una palabra y su pista, elegidas al azar según la dificultad.

    Si la dificultad escrita no existe en el banco, se usa "intermedio".
    Evita repetir las palabras de la lista "jugadas" mientras queden otras.
    """
    # Se pasa a minúsculas y se quitan espacios para aceptar "Facil " o "FACIL".
    nivel = dificultad.lower().strip()
    if nivel not in BANCO_PALABRAS:
        nivel = "intermedio"

    # Se trabaja con una copia de la lista para no borrar palabras del banco.
    disponibles = list(BANCO_PALABRAS[nivel])
    for palabra, pista in BANCO_PALABRAS[nivel]:
        if jugadas and palabra in jugadas:
            disponibles.remove((palabra, pista))  # elimina por valor

    # Si ya se jugaron todas las del nivel, vuelven a estar disponibles.
    if not disponibles:
        disponibles = list(BANCO_PALABRAS[nivel])
    return random.choice(disponibles)


def mostrar_estado(palabra: str, letras_adivinadas: set[str], letras_usadas: set[str], fallos: int, max_fallos: int, pista: str) -> None:
    """Imprime el estado actual de la partida: dibujo, palabra, pista y letras."""
    # Se elige el dibujo según los fallos; min() evita salirse de la lista.
    indice_dibujo = min(fallos, len(ETAPAS_AHORCADO) - 1)
    print(ETAPAS_AHORCADO[indice_dibujo])

    # Cada letra adivinada se muestra y las demás se ocultan con "_".
    tablero = " ".join([letra if letra in letras_adivinadas else "_" for letra in palabra])
    print(f"Palabra: {tablero}")
    print(f"Pista:   {pista}")
    print(f"Fallos:  {fallos}/{max_fallos}")

    # Las letras usadas se muestran en orden alfabético, o "Ninguna" si no hay.
    usadas_ordenadas = ", ".join(sorted(letras_usadas)) if letras_usadas else "Ninguna"
    print(f"Letras usadas: {usadas_ordenadas}\n")


def solicitar_letra(letras_usadas: set[str]) -> str:
    """Pide una letra al jugador y repite la pregunta hasta que sea válida.

    Una letra es válida si es un solo carácter de la A a la Z y no se usó antes.
    """
    while True:
        # strip() quita espacios y upper() deja la letra en mayúscula
        # para compararla con la palabra, que está en mayúsculas.
        entrada = input("Ingresa una sola letra (A-Z): ").strip().upper()

        # Validación 1: un solo carácter, de la A a la Z (sin tildes ni Ñ).
        if len(entrada) != 1 or not "A" <= entrada <= "Z":
            print("Entrada no válida: escribe exactamente una letra de la A a la Z.")
            continue

        # Validación 2: no se puede repetir una letra ya probada.
        if entrada in letras_usadas:
            print(f"Ya probaste la letra '{entrada}'. Intenta con otra.")
            continue

        # Si pasó las dos validaciones, se devuelve la letra.
        return entrada


def preguntar_jugar_de_nuevo() -> bool:
    """Pregunta si quiere jugar otra vez y devuelve True (si) o False (no).

    Repite la pregunta hasta recibir una respuesta válida.
    """
    while True:
        # Se pasa a minúsculas y se quitan espacios para aceptar "SI", " no ", etc.
        respuesta = input("¿Jugar de nuevo? (si / no): ").strip().lower()
        if respuesta in ("si", "sí", "s"):
            return True
        if respuesta in ("no", "n"):
            return False
        print("Respuesta no válida: escribe si o no.")


def jugar_ahorcado(jugadas: list[str]) -> tuple[str, bool]:
    """Controla una partida completa y devuelve (palabra, True si ganó)."""
    mostrar_titulo("JUEGO DEL AHORCADO", "LÓGICA DE PROGRAMACIÓN")
    dificultad = input("Elige dificultad (facil / intermedio / dificil): ")
    palabra, pista = elegir_palabra(dificultad, jugadas)

    # Variables iniciales de la partida.
    max_fallos = len(ETAPAS_AHORCADO) - 1  # un fallo por cada parte del dibujo
    fallos = 0
    letras_adivinadas: set[str] = set()  # letras correctas que ya dijo el jugador
    letras_usadas: set[str] = set()      # todas las letras probadas (correctas o no)
    objetivo = set(palabra)              # letras distintas que hay que adivinar

    # El juego sigue mientras queden intentos y falten letras por adivinar.
    # issubset() es True cuando todas las letras del objetivo ya fueron adivinadas.
    while fallos < max_fallos and not objetivo.issubset(letras_adivinadas):
        mostrar_estado(palabra, letras_adivinadas, letras_usadas, fallos, max_fallos, pista)
        letra = solicitar_letra(letras_usadas)
        letras_usadas.add(letra)

        if letra in objetivo:
            # Acierto: se guarda la letra para que aparezca en el tablero.
            letras_adivinadas.add(letra)
            print(f"¡Bien! La letra '{letra}' está en la palabra.")
        else:
            # Fallo: se suma uno y el dibujo avanza a la siguiente etapa.
            fallos += 1
            print(f"La letra '{letra}' no está en la palabra.")

    # Al salir del ciclo se muestra el estado final y luego el resultado.
    mostrar_estado(palabra, letras_adivinadas, letras_usadas, fallos, max_fallos, pista)
    gano = objetivo.issubset(letras_adivinadas)
    if gano:
        print(f"¡Ganaste! Adivinaste la palabra '{palabra}'.")
    else:
        print(f"¡Game Over! Te quedaste sin intentos. La palabra era '{palabra}'.")

    return palabra, gano


def mostrar_resumen(titulo: str = "RESUMEN", **datos) -> None:
    """Imprime datos con nombre (**datos llega como diccionario)."""
    mostrar_titulo(titulo)
    for nombre, valor in datos.items():
        print(f"{nombre.capitalize()}: {valor}")


def main() -> None:
    """Repite partidas y al final muestra el resumen de la sesión."""
    jugadas: list[str] = []      # palabras que ya salieron
    resultados: tuple = ()       # un True o False por cada partida
    ultimas: list[str] = []      # las 3 palabras más recientes
    marcador = {"ganadas": 0, "perdidas": 0}

    jugar = True
    while jugar:
        palabra, gano = jugar_ahorcado(jugadas)

        jugadas.append(palabra)          # agrega al final de la lista
        ultimas.insert(0, palabra)       # inserta al inicio
        if len(ultimas) > 3:
            ultimas.pop()                # elimina la última (la más antigua)
        resultados += (gano,)            # concatena creando una tupla nueva

        # Se actualiza el valor del diccionario según su clave.
        clave = "ganadas" if gano else "perdidas"
        marcador[clave] += 1

        # La pregunta también deja visible el resultado antes de cerrar.
        jugar = preguntar_jugar_de_nuevo()

    mostrar_resumen(
        partidas=len(resultados),
        victorias=resultados.count(True),
        derrotas=resultados.count(False),
    )

    # En el detalle no se muestran los contadores que quedaron en cero.
    for clave in list(marcador.keys()):
        if marcador[clave] == 0:
            del marcador[clave]
    print(f"Marcador: {marcador}")
    print(f"Total contado: {sum(marcador.values())}")

    print(f"Últimas palabras: {', '.join(ultimas)}")
    jugadas.sort()                       # orden alfabético
    print(f"Palabras jugadas (A-Z): {', '.join(jugadas)}")
    print("¡Gracias por jugar!")


# Este bloque solo se ejecuta al correr el archivo directamente,
# no cuando se importa desde otro programa.
if __name__ == "__main__":
    main()