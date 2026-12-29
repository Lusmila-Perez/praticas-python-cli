<div align="center">

🌎 [🇧🇷 Português](#-português) · [🇪🇸 Español](#-español)

</div>

---

# 🇧🇷 Português
# 02 — Contador de Palavras

Exercício prático de console em Python desenvolvido para reforçar leitura de arquivos, tratamento de erros, expressões regulares e contagem de frequências. O programa solicita o caminho de um arquivo de texto (`.txt`), calcula o total de palavras e exibe as 10 palavras mais frequentes.

## Funcionalidades
- Leitura de arquivo de texto com codificação `UTF-8` usando gerenciador de contexto (`with open`).
- Validação de caminho vazio e saída limpa com código de status.
- Tratamento de erros para arquivo inexistente (`FileNotFoundError`) e problemas de codificação (`UnicodeDecodeError`).
- Normalização para minúsculas e separação de palavras com expressões regulares (`re`).
- Aviso amigável quando o arquivo está vazio ou sem palavras reconhecíveis.
- Contagem total e ranking das 10 palavras mais frequentes usando `collections.Counter`.

## Requisitos
- Python 3.x (não requer bibliotecas externas).

## Como executar
1. Clone ou baixe este repositório.
2. Abra um terminal na pasta do exercício (`02_contador_palabras`).
3. Execute o arquivo:

```bash
python contar_palabras.py
```

*(Em alguns sistemas, pode ser `python3 contar_palabras.py`.)*

# 🇪🇸 Español
# 02 — Contador de Palabras

Ejercicio práctico de consola en Python desarrollado para reforzar lectura de archivos, manejo de errores, expresiones regulares y conteo de frecuencias. El programa solicita la ruta de un archivo de texto (`.txt`), calcula el total de palabras y muestra las 10 palabras más frecuentes.

## Características
- Lectura de archivo de texto con codificación `UTF-8` usando administrador de contexto (`with open`).
- Validación de ruta vacía y salida limpia con código de estado.
- Manejo de errores para archivo inexistente (`FileNotFoundError`) y problemas de codificación (`UnicodeDecodeError`).
- Normalización a minúsculas y separación de palabras con expresiones regulares (`re`).
- Aviso claro cuando el archivo está vacío o no contiene palabras reconocibles.
- Conteo total y ranking de las 10 palabras más frecuentes usando `collections.Counter`.

## Requisitos
- Python 3.x (no requiere librerías externas).

## Cómo ejecutarlo
1. Clona o descarga este repositorio.
2. Abre una terminal en la carpeta del ejercicio (`02_contador_palabras`).
3. Ejecuta el archivo:

```bash
python contar_palabras.py
```

*(En algunos sistemas puede ser `python3 contar_palabras.py`.)*
