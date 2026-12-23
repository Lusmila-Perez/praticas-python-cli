"""Programa CLI para contar palabras en un archivo de texto.

Solicita la ruta, valida entradas y codificación, calcula el total de
palabras y muestra el top 10 de frecuencias.
"""

from collections import Counter
import re

archivo = input("Introduce la ruta del archivo de texto: ").strip()

if not archivo:
    print("No ingresaste ninguna ruta.")
    raise SystemExit(1)

try:
    with open(archivo, "r", encoding="utf-8") as f:
        texto = f.read()
except FileNotFoundError:
    print("El archivo especificado no existe.")
    raise SystemExit(1)
except UnicodeDecodeError:
    print("No se pudo leer el archivo en UTF-8. Verifica su codificación (por ejemplo, ANSI/Latin-1).")
    raise SystemExit(1)

palabras = re.findall(r"\w+", texto.lower())
total_palabras = len(palabras)

if total_palabras == 0:
    print("El archivo está vacío o no contiene palabras reconocibles.")
    raise SystemExit(0)

print(f"Total palabras: {total_palabras}")

contador = Counter(palabras)
mas_comunes = contador.most_common(10)

print("Palabras más frecuentes:")
for palabra, freq in mas_comunes:
    print(f"{palabra}: {freq}")
