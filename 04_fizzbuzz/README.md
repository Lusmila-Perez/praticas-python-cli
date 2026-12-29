<div align="center">

🌎 [🇧🇷 Português](#-português) · [🇪🇸 Español](#-español)

</div>

---

# 🇧🇷 Português
# 04 — FizzBuzz

Script em Python que percorre os números de `1` até o limite informado (`50` por padrão) aplicando as regras clássicas do FizzBuzz com validação de múltiplos e do parâmetro de entrada, sem dependências externas.

## O que este exercício pratica
- Laço `for` com `range(1, limite + 1)` para incluir o limite superior.
- Operador de módulo (`%`) e ordem correta das condições (`i % 3 == 0 and i % 5 == 0` antes dos casos individuais).
- Função parametrizada com *type hints* (`limite: int = 50 -> None`) e validação com `ValueError` para valores menores que `1`.
- Estrutura modular com `if __name__ == "__main__":`.

## Como executar
```bash
git clone [https://github.com/Lusmila-Perez/practicas-python-cli.git](https://github.com/Lusmila-Perez/practicas-python-cli.git)
cd praticas-python-cli
python 04_fizzbuzz/fizzbuzz.py
```

## Exemplos de saída
- `1`, `2`, `Fizz`, `4`, `Buzz`
- `15` → `FizzBuzz`
- `30` → `FizzBuzz`
- `45` → `FizzBuzz`
- `50` → `Buzz`

---

# 🇪🇸 Español
# 04 — FizzBuzz

Script en Python que recorre los números del `1` hasta el límite indicado (`50` por defecto) aplicando las reglas clásicas de FizzBuzz con validación de múltiplos y del parámetro de entrada, sin librerías externas.

## Qué practica este ejercicio
- Bucle `for` con `range(1, limite + 1)` para incluir el límite superior.
- Operador módulo (`%`) y orden correcto de las condiciones (`i % 3 == 0 and i % 5 == 0` antes de los casos individuales).
- Función parametrizada con *type hints* (`limite: int = 50 -> None`) y validación con `ValueError` para valores menores a `1`.
- Punto de entrada estándar con `if __name__ == "__main__":`.

## Cómo ejecutar
```bash
git clone [https://github.com/Lusmila-Perez/practicas-python-cli.git](https://github.com/Lusmila-Perez/practicas-python-cli.git)
cd praticas-python-cli
python 04_fizzbuzz/fizzbuzz.py
```

## Ejemplos de salida
- `1`, `2`, `Fizz`, `4`, `Buzz`
- `15` → `FizzBuzz`
- `30` → `FizzBuzz`
- `45` → `FizzBuzz`
- `50` → `Buzz`
