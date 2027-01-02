"""Crea datos.csv (si no existe), calcula estadísticas y genera un scatter plot."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

def crear_csv_ejemplo(ruta_csv: Path) -> None:
    """Genera un CSV de ejemplo con dos columnas numéricas en UTF-8."""
    datos = pd.DataFrame(
        {
            "col1": [10, 12, 15, 18, 20, 22, 25, 28, 30, 35],
            "col2": [22, 25, 31, 29, 38, 41, 45, 49, 52, 60],
        }
    )
    ruta_csv.parent.mkdir(parents=True, exist_ok=True)
    datos.to_csv(ruta_csv, index=False, encoding="utf-8")


def calcular_estadisticas(
    df: pd.DataFrame, col1: str, col2: str
) -> dict[str, dict[str, float]]:
    """Calcula media, mediana y desviación estándar muestral (ddof=1)."""
    estadisticas: dict[str, dict[str, float]] = {}

    for col in (col1, col2):
        serie = pd.to_numeric(df[col], errors="raise")
        estadisticas[col] = {
            "media": float(serie.mean()),
            "mediana": float(serie.median()),
            "desviacion_estandar": float(serie.std(ddof=1)),
        }

    return estadisticas


def generar_scatter(
    df: pd.DataFrame, col1: str, col2: str, salida_png: Path
) -> None:
    """Traza y guarda el gráfico de dispersión de col1 vs. col2."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.scatter(df[col1], df[col2])
    ax.set_title(f"Dispersión: {col1} vs. {col2}")
    ax.set_xlabel(col1)
    ax.set_ylabel(col2)
    ax.grid(True, linestyle="--", alpha=0.4)
    fig.tight_layout()

    fig.savefig(salida_png, dpi=150)
    plt.show()
    plt.close(fig)


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    ruta_csv = base_dir / "datos.csv"
    salida_png = base_dir / "scatter_col1_col2.png"

    crear_csv_ejemplo(ruta_csv)

    df = pd.read_csv(ruta_csv, encoding="utf-8")
    if len(df.columns) < 2:
        raise ValueError("El CSV debe tener al menos dos columnas.")

    col1, col2 = df.columns[0], df.columns[1]
    stats = calcular_estadisticas(df, col1, col2)

    print(f"CSV listo en: {ruta_csv} ({len(df)} filas)")
    for col, valores in stats.items():
        print(
            f"- {col}: media={valores['media']:.2f}, "
            f"mediana={valores['mediana']:.2f}, "
            f"desv_std={valores['desviacion_estandar']:.2f}"
        )

    generar_scatter(df, col1, col2, salida_png)
    print(f"Gráfico guardado en: {salida_png}")


if __name__ == "__main__":
    main()
