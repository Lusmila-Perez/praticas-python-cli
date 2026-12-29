#FizzBuzz del 1 al 50 con validación de múltiplos.


def fizzbuzz(limite: int = 50) -> None:
    """Imprime la secuencia FizzBuzz desde 1 hasta limite (inclusive)."""
    if limite < 1:
        raise ValueError("El límite debe ser mayor o igual a 1.")

    for i in range(1, limite + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)


if __name__ == "__main__":
    fizzbuzz(50)
