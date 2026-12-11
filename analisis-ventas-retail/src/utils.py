"""
Utilidades de visualización compartidas por los notebooks del proyecto.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent.parent
CARPETA_FIGURAS = ROOT / "reports" / "figures"

PALETA = "viridis"
PALETA_CATEGORIAS = {
    "Electrónica": "#4C72B0",
    "Ropa": "#DD8452",
    "Hogar": "#55A868",
    "Deportes": "#C44E52",
    "Alimentos": "#8172B3",
    "Belleza": "#937860",
}


def configurar_estilo() -> None:
    """Aplica un estilo consistente a todas las figuras del proyecto."""
    sns.set_theme(style="whitegrid", palette=PALETA, font_scale=1.05)
    plt.rcParams.update(
        {
            "figure.figsize": (11, 5.5),
            "figure.dpi": 100,
            "axes.titlesize": 14,
            "axes.titleweight": "bold",
            "axes.labelsize": 11,
            "figure.titlesize": 16,
        }
    )


def guardar_figura(fig: plt.Figure, nombre: str) -> Path:
    """Guarda la figura en reports/figures/ con formato estándar del proyecto."""
    CARPETA_FIGURAS.mkdir(parents=True, exist_ok=True)
    destino = CARPETA_FIGURAS / f"{nombre}.png"
    fig.savefig(destino, dpi=150, bbox_inches="tight", facecolor="white")
    return destino


def fmt_cop(valor: float, decimales: int = 0) -> str:
    """Formatea un valor en pesos colombianos compacto (ej: $1.234 M)."""
    if abs(valor) >= 1_000_000:
        return f"${valor / 1_000_000:,.{decimales + 1}f} M"
    if abs(valor) >= 1_000:
        return f"${valor / 1_000:,.{decimales}f} k"
    return f"${valor:,.{decimales}f}"
