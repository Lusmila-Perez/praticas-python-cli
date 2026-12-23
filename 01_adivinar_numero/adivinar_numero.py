#Juego de adivinar número en Python donde el usuario tenga que adivinar un número del 1 al 100, y el programa dé pistas 'mayor' o 'menor'.
import random

def adivinar_numero():
    numero_secreto = random.randint(1, 100)
    intentos = 0

    try:
        while True:
            entrada = input("Adivina el número (1 al 100): ").strip()

            # 1. Validar que sea un número entero
            try:
                adivinar = int(entrada)
            except ValueError:
                print("Entrada no válida. Escribe solo un número entero (ej. 42).")
                continue

            # 2. Validar que esté dentro del rango permitido
            if not 1 <= adivinar <= 100:
                print("El número debe estar entre 1 y 100.")
                continue

            # 3. Contar el intento válido y dar pistas
            intentos += 1
            print(f"Intento {intentos}")

            if adivinar == numero_secreto:
                print(f"¡Felicidades! Adivinaste el número en {intentos} intentos.")
                break
            elif adivinar < numero_secreto:
                print("El número es mayor.")
            else:
                print("El número es menor.")
    except KeyboardInterrupt:
        print("\nJuego cancelado por el usuario. ¡Hasta la próxima!")

if __name__ == "__main__":
    adivinar_numero()
