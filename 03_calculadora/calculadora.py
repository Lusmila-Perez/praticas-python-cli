"""Calculadora CLI simple con bucle interactivo y manejo de errores."""


def sumar(a: float, b: float) -> float:
    return a + b


def restar(a: float, b: float) -> float:
    return a - b


def multiplicar(a: float, b: float) -> float:
    return a * b


def dividir(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero.")
    return a / b


OPERACIONES = {
    "+": sumar,
    "suma": sumar,
    "-": restar,
    "resta": restar,
    "*": multiplicar,
    "multiplicacion": multiplicar,
    "multiplicación": multiplicar,
    "/": dividir,
    "division": dividir,
    "división": dividir,
}


def calculadora() -> None:
    print("Calculadora CLI. Escribe 'salir' para terminar.")

    try:
        while True:
            operacion = input("\nOperación (+, -, *, / o suma, resta, multiplicacion, division, salir): ").strip().lower()

            if operacion == "salir":
                print("¡Hasta luego!")
                break

            if operacion not in OPERACIONES:
                print("Operación no válida. Intenta de nuevo.")
                continue

            try:
                num1 = float(input("Primer número: ").strip().replace(",", "."))
                num2 = float(input("Segundo número: ").strip().replace(",", "."))
            except ValueError:
                print("Entrada no válida. Escribe números (ej. 10 o 3.5).")
                continue

            try:
                resultado = OPERACIONES[operacion](num1, num2)
            except ZeroDivisionError as error:
                print(f"Error: {error}")
                continue

            print(f"Resultado: {resultado}")
    except KeyboardInterrupt:
        print("\nPrograma interrumpido por el usuario. ¡Hasta luego!")


if __name__ == "__main__":
    calculadora()
