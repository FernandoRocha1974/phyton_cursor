def sumar(a: float, b: float) -> float:
    return a + b


def restar(a: float, b: float) -> float:
    return a - b


def multiplicar(a: float, b: float) -> float:
    return a * b


def dividir(a: float, b: float) -> float | None:
    if b == 0:
        print("Error: no se puede dividir por cero.")
        return None
    return a / b


OPERACIONES = {
    "suma": sumar,
    "resta": restar,
    "multiplicacion": multiplicar,
    "multiplicación": multiplicar,
    "division": dividir,
    "división": dividir,
}


def pedir_numero(mensaje: str) -> float:
    while True:
        valor = input(mensaje)
        try:
            return float(valor)
        except ValueError:
            print("Por favor, introduce un número válido.")


def main() -> None:
    print("Calculadora sencilla")
    print('Operaciones: "suma", "resta", "multiplicacion", "division"')
    print('Escribe "salir" para terminar.\n')

    while True:
        operacion = input("Ingresa la operación: ").strip().lower()

        if operacion == "salir":
            print("Saliendo de la calculadora. ¡Hasta luego!")
            break

        if operacion not in OPERACIONES:
            print("Operación no válida. Intenta de nuevo.\n")
            continue

        num1 = pedir_numero("Ingresa el primer número: ")
        num2 = pedir_numero("Ingresa el segundo número: ")

        funcion = OPERACIONES[operacion]
        resultado = funcion(num1, num2)

        # Para división por cero, resultado será None
        if resultado is not None:
            print(f"Resultado: {resultado}\n")


if __name__ == "__main__":
    main()


