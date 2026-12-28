<div align="center">

🌎 [🇧🇷 Português](#-português) · [🇪🇸 Español](#-español)

</div>

---

# 🇧🇷 Português
# 03 — Calculadora CLI

Script interativo de linha de comando em Python para realizar operações matemáticas básicas (`+`, `-`, `*`, `/` ou por nome) em loop até o usuário digitar `salir` ou interromper com `Ctrl+C`, sem dependências externas.

## O que este exercício pratica
- Despacho de operações com dicionário de funções (`OPERACIONES`) para evitar cadeias longas de `if`/`elif`.
- Normalização de entrada com `.strip().lower()` e conversão decimal com `.replace(",", ".")` para `float`.
- Tratamento de erros em camadas: `ValueError` para entradas inválidas, `ZeroDivisionError` para divisão por zero e `KeyboardInterrupt` para saída limpa.
- Estrutura modular com `if __name__ == "__main__":`.

## Como executar
```bash
git clone [https://github.com/Lusmila-Perez/praticas-python-cli.git](https://github.com/Lusmila-Perez/praticas-python-cli.git)
cd praticas-python-cli
python 03_calculadora_cli/calculadora.py
```

## Exemplos de uso
- **Soma normal:** `+`, `10`, `5` → `Resultado: 15.0`
- **Decimal com vírgula:** `/`, `10`, `2,5` → `Resultado: 4.0`
- **Divisão por zero:** `/`, `8`, `0` → `Error: No se puede dividir entre cero.` (o loop continua)
- **Encerrar:** `salir` → `¡Hasta luego!`

---

# 🇪🇸 Español
# 03 — Calculadora CLI

Script interactivo de línea de comandos en Python para ejecutar operaciones matemáticas básicas (`+`, `-`, `*`, `/` o por nombre) en bucle hasta escribir `salir` o interrumpir con `Ctrl+C`, sin librerías externas.

## Qué practica este ejercicio
- Despacho de funciones mediante diccionario (`OPERACIONES`) para mantener el flujo limpio.
- Normalización de entrada con `.strip().lower()` y soporte de coma decimal con `.replace(",", ".")` hacia `float`.
- Manejo de excepciones: `ValueError` en entradas no numéricas, `ZeroDivisionError` en división por cero y `KeyboardInterrupt` en cierres manuales.
- Punto de entrada estándar con `if __name__ == "__main__":`.

## Cómo ejecutar
```bash
git clone [https://github.com/Lusmila-Perez/praticas-python-cli.git](https://github.com/Lusmila-Perez/praticas-python-cli.git)
cd praticas-python-cli
python 03_calculadora_cli/calculadora.py
```

## Ejemplos de uso
- **Suma normal:** `+`, `10`, `5` → `Resultado: 15.0`
- **Decimal con coma:** `/`, `10`, `2,5` → `Resultado: 4.0`
- **División por cero:** `/`, `8`, `0` → `Error: No se puede dividir entre cero.` (el bucle continúa)
- **Salida:** `salir` → `¡Hasta luego!`
