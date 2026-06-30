from colorama import Fore, Style

def crear_matriz_vacia() -> list:
    matriz = []
    for i in range(3):
        fila_vacia = []
        for j in range(3):
            fila_vacia.append("")
        matriz.append(fila_vacia)
    return matriz

def linea_a_matriz(linea: str) -> list:
    matriz = crear_matriz_vacia()
    for i in range(3):
        for j in range(3):
            matriz[i][j] = linea[i * 3 + j]
    return matriz


def leer_partida(archivo) -> list:
    linea = archivo.readline()
    if linea == "":
        return None
    return linea_a_matriz(linea)


def mostrar_matriz(matriz: list):
    for i in range(3):
        for j in range(3):
            print(f"{matriz[i][j]:<4}", end="")
        print("")


def verificar_linea(a: str, b: str, c: str) -> str:
    if a == b == c and a != "":
        return a
    return ""


def analizar_horizontales(matriz: list) -> str:
    ganador = ""
    for i in range(3):
        resultado = verificar_linea(matriz[i][0], matriz[i][1], matriz[i][2])
        if resultado != "":
            ganador = resultado
    return ganador


def analizar_verticales(matriz: list) -> str:
    ganador = ""
    for j in range(3):
        resultado = verificar_linea(matriz[0][j], matriz[1][j], matriz[2][j])
        if resultado != "":
            ganador = resultado
    return ganador


def analizar_diagonal_principal(matriz: list) -> str:
    return verificar_linea(matriz[0][0], matriz[1][1], matriz[2][2])


def analizar_diagonal_secundaria(matriz: list) -> str:
    return verificar_linea(matriz[0][2], matriz[1][1], matriz[2][0])


def determinar_resultado(matriz: list) -> str:
    ganador = analizar_horizontales(matriz)
    if ganador == "":
        ganador = analizar_verticales(matriz)
    if ganador == "":
        ganador = analizar_diagonal_principal(matriz)
    if ganador == "":
        ganador = analizar_diagonal_secundaria(matriz)
    if ganador != "":
        return "Gano " + ganador
    return "Empate"


def crear_estadisticas() -> dict:
    return {"X": 0, "O": 0, "Empates": 0}


def actualizar_estadisticas(estadisticas: dict, resultado: str) -> dict:
    if resultado == "Gano X":
        estadisticas["X"] += 1
    elif resultado == "Gano O":
        estadisticas["O"] += 1
    else:
        estadisticas["Empates"] += 1
    return estadisticas


def mostrar_estadisticas(estadisticas: dict):
    total = estadisticas["X"] + estadisticas["O"] + estadisticas["Empates"]
    print(Fore.MAGENTA + Style.BRIGHT + "Partidas procesadas:", total)
    print("Gano X:", estadisticas["X"])
    print("Gano O:", estadisticas["O"])
    print("Empates:", estadisticas["Empates"])


def main():
    estadisticas = crear_estadisticas()
    archivo = open("partidas.txt", "r")
    matriz = leer_partida(archivo)
    while matriz != None:
        print(Fore.GREEN+ Style.BRIGHT + "")
        mostrar_matriz(matriz)
        print("")
        resultado = determinar_resultado(matriz)
        print("Resultado:", resultado)
        estadisticas = actualizar_estadisticas(estadisticas, resultado)
        matriz = leer_partida(archivo)
    archivo.close()
    print(Fore.CYAN + Style.BRIGHT + "=" * 50)
    print(Fore.CYAN + Style.BRIGHT + "|        Resultados de Pastidas TA-TE-TI         |")
    print(Fore.CYAN + Style.BRIGHT + "=" * 50)
    mostrar_estadisticas(estadisticas)


main()