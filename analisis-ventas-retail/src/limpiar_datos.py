"""
Limpieza y transformación del dataset de ventas retail.

Cada función aplica UN paso de limpieza documentado y devuelve métricas
para la evidencia del proceso (conteos antes/después). El pipeline completo
genera:

    data/processed/ventas_limpio.csv
    docs/evidencia/04_informe_calidad.md

Uso:
    python src/limpiar_datos.py
"""
from __future__ import annotations

import unicodedata
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "ventas_raw.csv"
PROCESSED = ROOT / "data" / "processed" / "ventas_limpio.csv"
INFORME_CALIDAD = ROOT / "docs" / "evidencia" / "04_informe_calidad.md"

CATEGORIAS_CANONICAS = {
    "electronica": "Electrónica",
    "ropa": "Ropa",
    "hogar": "Hogar",
    "deportes": "Deportes",
    "alimentos": "Alimentos",
    "belleza": "Belleza",
}

CANALES_CANONICOS = {
    "tienda fisica": "Tienda física",
    "tienda física": "Tienda física",
    "online": "Online",
    "catalogo": "Catálogo",
    "catálogo": "Catálogo",
}

PAGOS_CANONICOS = {
    "tarjeta credito": "Tarjeta crédito",
    "tarjeta crédito": "Tarjeta crédito",
    "tarjeta debito": "Tarjeta débito",
    "tarjeta débito": "Tarjeta débito",
    "pse/nequi": "PSE/Nequi",
    "efectivo": "Efectivo",
}

REGIONES_CANONICAS = {
    "antioquia": "Antioquia",
    "bogota d.c.": "Bogotá D.C.",
    "valle del cauca": "Valle del Cauca",
    "costa caribe": "Costa Caribe",
    "eje cafetero": "Eje Cafetero",
    "santanderes": "Santanderes",
}

DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

MESES = {
    1: "Enero", 2: "Febrero", 3: "Marzo", 4: "Abril", 5: "Mayo", 6: "Junio",
    7: "Julio", 8: "Agosto", 9: "Septiembre", 10: "Octubre", 11: "Noviembre",
    12: "Diciembre",
}


# ---------------------------------------------------------------------------
# Funciones auxiliares
# ---------------------------------------------------------------------------
def quitar_acentos(texto: str) -> str:
    """Elimina acentos de una cadena (para comparar sin distinguir tildes)."""
    return "".join(
        c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn"
    )


def estandarizar_texto(valor: Any) -> str:
    """Normaliza espacios y mayúsculas/minúsculas de un texto."""
    if pd.isna(valor):
        return valor
    return " ".join(str(valor).strip().split())


def estandarizar_categoria(valor: Any) -> str:
    """Convierte cualquier variante de categoría a su forma canónica."""
    if pd.isna(valor):
        return valor
    clave = quitar_acentos(estandarizar_texto(valor)).lower()
    return CATEGORIAS_CANONICAS.get(clave, estandarizar_texto(valor))


def estandarizar_canal(valor: Any) -> str:
    if pd.isna(valor):
        return valor
    clave = quitar_acentos(estandarizar_texto(valor)).lower()
    return CANALES_CANONICOS.get(clave, estandarizar_texto(valor))


def estandarizar_pago(valor: Any) -> str:
    if pd.isna(valor):
        return valor
    clave = quitar_acentos(estandarizar_texto(valor)).lower()
    return PAGOS_CANONICOS.get(clave, estandarizar_texto(valor))


def estandarizar_region(valor: Any) -> str:
    if pd.isna(valor):
        return np.nan
    clave = quitar_acentos(estandarizar_texto(valor)).lower()
    return REGIONES_CANONICAS.get(clave, estandarizar_texto(valor))


def calcular_venta_total(
    cantidad: pd.Series | float, precio: pd.Series | float, descuento: pd.Series | float
) -> pd.Series | float:
    """venta_total = cantidad * precio_unitario * (1 - descuento)."""
    return np.round(np.asarray(cantidad) * np.asarray(precio) * (1 - np.asarray(descuento)), 2)


# ---------------------------------------------------------------------------
# Pasos de limpieza
# ---------------------------------------------------------------------------
def eliminar_duplicados(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    n_antes = len(df)
    df = df.drop_duplicates(subset=[c for c in df.columns if c != "id_venta"]).copy()
    df = df.drop_duplicates(subset=["id_venta"]).copy()
    return df, {"duplicados_eliminados": n_antes - len(df), "filas_restantes": len(df)}


def estandarizar_categorias_texto(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    df = df.copy()
    antes = df["categoria"].nunique(dropna=True)
    df["categoria"] = df["categoria"].map(estandarizar_categoria)
    df["canal"] = df["canal"].map(estandarizar_canal)
    df["metodo_pago"] = df["metodo_pago"].map(estandarizar_pago)
    df["region"] = df["region"].map(estandarizar_region)
    despues = df["categoria"].nunique(dropna=True)
    return df, {
        "categorias_unicas_antes": int(antes),
        "categorias_unicas_despues": int(despues),
    }


def convertir_fechas(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    df = df.copy()
    antes = len(df)
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    invalidas = int(df["fecha"].isna().sum())
    df = df.dropna(subset=["fecha"]).copy()
    return df, {
        "fechas_invalidas_eliminadas": invalidas,
        "filas_eliminadas_paso_fechas": antes - len(df),
    }


def filtrar_valores_invalidos(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Elimina cantidades no positivas (devoluciones mal registradas) y precios en cero."""
    df = df.copy()
    n_antes = len(df)
    negativos = int((df["cantidad"] <= 0).sum())
    precios_cero = int((df["precio_unitario"] <= 0).sum())
    df = df[(df["cantidad"] > 0) & (df["precio_unitario"] > 0)].copy()
    return df, {
        "cantidad_no_positiva_eliminada": negativos,
        "precio_no_positivo_eliminado": precios_cero,
        "filas_eliminadas_paso_invalidos": n_antes - len(df),
    }


def imputar_faltantes(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """descuento faltante → 0; región faltante → 'Sin región'; calificación se conserva como NaN."""
    df = df.copy()
    desc_nan = int(df["descuento"].isna().sum())
    reg_nan = int(df["region"].isna().sum())
    cal_nan = int(df["calificacion_cliente"].isna().sum())

    df["descuento"] = df["descuento"].fillna(0.0).clip(0.0, 0.5)
    df["region"] = df["region"].fillna("Sin región")
    df["calificacion_cliente"] = df["calificacion_cliente"].where(
        df["calificacion_cliente"].between(1, 5), np.nan
    )
    return df, {
        "descuento_imputado_a_cero": desc_nan,
        "region_imputada_sin_region": reg_nan,
        "calificacion_sin_datos_conservada": cal_nan,
    }


def recalcular_ventas(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Recalcula venta_total con la fórmula oficial y registra discrepancias del dato crudo."""
    df = df.copy()
    esperado = calcular_venta_total(df["cantidad"], df["precio_unitario"], df["descuento"])
    discrepancias = int((np.abs(df["venta_total"] - esperado) > 0.01).sum())
    df["venta_total"] = esperado
    return df, {"totales_corregidos": discrepancias}


def agregar_columnas_temporales(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    df = df.copy()
    df["anio"] = df["fecha"].dt.year
    df["mes"] = df["fecha"].dt.month
    df["nombre_mes"] = df["mes"].map(MESES)
    df["trimestre"] = df["fecha"].dt.quarter
    df["dia_semana"] = df["fecha"].dt.dayofweek
    df["nombre_dia"] = pd.Categorical(
        df["dia_semana"].map(dict(enumerate(DIAS_SEMANA))), categories=DIAS_SEMANA, ordered=True
    )
    df["anio_mes"] = df["fecha"].dt.to_period("M").astype(str)
    return df, {"columnas_temporales_agregadas": 7}


def pipeline(df_raw: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Ejecuta todos los pasos de limpieza en orden y devuelve el resumen."""
    resumen: dict[str, Any] = {"filas_iniciales": len(df_raw)}
    df = df_raw

    for paso in (
        eliminar_duplicados,
        estandarizar_categorias_texto,
        convertir_fechas,
        filtrar_valores_invalidos,
        imputar_faltantes,
        recalcular_ventas,
        agregar_columnas_temporales,
    ):
        df, metricas = paso(df)
        resumen.update(metricas)

    resumen["filas_finales"] = len(df)
    resumen["filas_eliminadas_total"] = resumen["filas_iniciales"] - resumen["filas_finales"]
    return df, resumen


def escribir_informe_calidad(resumen: dict[str, Any]) -> None:
    """Genera el informe de calidad de datos (evidencia del proceso de limpieza)."""
    INFORME_CALIDAD.parent.mkdir(parents=True, exist_ok=True)
    lineas = [
        "# Informe de calidad de datos",
        "",
        "Generado automáticamente por `src/limpiar_datos.py` sobre "
        "`data/raw/ventas_raw.csv`.",
        "",
        "## Resumen de filas",
        "",
        "| Métrica | Valor |",
        "|---|---|",
        f"| Filas iniciales | {resumen['filas_iniciales']:,} |",
        f"| Filas finales | {resumen['filas_finales']:,} |",
        f"| Filas eliminadas | {resumen['filas_eliminadas_total']:,} |",
        "",
        "## Acciones de limpieza",
        "",
        "| Acción | Registros afectados |",
        "|---|---|",
        f"| Duplicados eliminados | {resumen['duplicados_eliminados']:,} |",
        f"| Categorías unificadas (variantes → canónicas) | "
        f"{resumen['categorias_unicas_antes']} → {resumen['categorias_unicas_despues']} |",
        f"| Fechas inválidas eliminadas | {resumen['fechas_invalidas_eliminadas']:,} |",
        f"| Cantidades no positivas eliminadas | {resumen['cantidad_no_positiva_eliminada']:,} |",
        f"| Precios no positivos eliminados | {resumen['precio_no_positivo_eliminado']:,} |",
        f"| Descuentos faltantes imputados a 0 | {resumen['descuento_imputado_a_cero']:,} |",
        f"| Regiones faltantes imputadas a 'Sin región' | "
        f"{resumen['region_imputada_sin_region']:,} |",
        f"| Calificaciones faltantes conservadas (NaN) | "
        f"{resumen['calificacion_sin_datos_conservada']:,} |",
        f"| venta_total recalculados con discrepancia | {resumen['totales_corregidos']:,} |",
        "",
        "## Criterios aplicados",
        "",
        "- `venta_total = cantidad × precio_unitario × (1 − descuento)`.",
        "- Las cantidades negativas se tratan como devoluciones mal registradas y se "
        "excluyen del análisis de ventas.",
        "- Las calificaciones faltantes se conservan como `NaN` para no sesgar la "
        "satisfacción promedio.",
        "- Se agregaron columnas temporales (`anio`, `mes`, `nombre_mes`, `trimestre`, "
        "`dia_semana`, `nombre_dia`, `anio_mes`) para el análisis exploratorio.",
        "",
    ]
    INFORME_CALIDAD.write_text("\n".join(lineas), encoding="utf-8")


def main() -> None:
    df_raw = pd.read_csv(RAW)
    df_limpio, resumen = pipeline(df_raw)

    PROCESSED.parent.mkdir(parents=True, exist_ok=True)
    df_limpio.to_csv(PROCESSED, index=False)
    escribir_informe_calidad(resumen)

    print(f"Datos procesados: {PROCESSED}")
    print(f"Informe de calidad: {INFORME_CALIDAD}")
    print(f"Filas: {resumen['filas_iniciales']:,} → {resumen['filas_finales']:,}")
    print(f"Columnas: {df_limpio.shape[1]}")


if __name__ == "__main__":
    main()
