"""
Pruebas unitarias del pipeline de limpieza de datos.

Ejecutar con: python -m pytest tests/ -q
"""
import numpy as np
import pandas as pd

from src.limpiar_datos import (
    calcular_venta_total,
    eliminar_duplicados,
    estandarizar_categoria,
    estandarizar_region,
    imputar_faltantes,
    pipeline,
)


# ---------------------------------------------------------------------------
# Estandarización
# ---------------------------------------------------------------------------
def test_categoria_variantes_convergen():
    variantes = ["Electrónica", " ELECTRONICA ", "electronica", "ELECTRÓNICA", "Electronica "]
    resultados = {estandarizar_categoria(v) for v in variantes}
    assert resultados == {"Electrónica"}


def test_categoria_valida_se_conserva():
    assert estandarizar_categoria("Deportes") == "Deportes"


def test_region_faltante_devuelve_nan():
    assert pd.isna(estandarizar_region(np.nan))


def test_region_estandar():
    assert estandarizar_region(" bogota d.c. ") == "Bogotá D.C."


# ---------------------------------------------------------------------------
# Regla de negocio
# ---------------------------------------------------------------------------
def test_calcular_venta_total_con_descuento():
    assert calcular_venta_total(2, 100_000, 0.1) == 180_000.0


def test_calcular_venta_total_sin_descuento():
    assert calcular_venta_total(3, 50_000, 0.0) == 150_000.0


def test_calcular_venta_total_es_vectorial():
    cantidades = pd.Series([1, 2])
    precios = pd.Series([10_000.0, 20_000.0])
    descuentos = pd.Series([0.0, 0.5])
    resultado = calcular_venta_total(cantidades, precios, descuentos)
    assert list(np.asarray(resultado)) == [10_000.0, 20_000.0]


# ---------------------------------------------------------------------------
# Pasos de limpieza
# ---------------------------------------------------------------------------
def test_eliminar_duplicados():
    df = pd.DataFrame(
        {
            "id_venta": ["V-1", "V-2", "V-3"],
            "fecha": ["2025-01-01"] * 3,
            "categoria": ["Ropa", "Ropa", "Ropa"],
            "cantidad": [1, 1, 2],
            "precio_unitario": [10.0, 10.0, 20.0],
        }
    )
    limpio, metricas = eliminar_duplicados(df)
    assert metricas["duplicados_eliminados"] == 1
    assert len(limpio) == 2


def test_imputar_faltantes():
    df = pd.DataFrame(
        {
            "descuento": [np.nan, 0.1],
            "region": [np.nan, "Antioquia"],
            "calificacion_cliente": [np.nan, 5.0],
        }
    )
    out, metricas = imputar_faltantes(df)
    assert out["descuento"].iloc[0] == 0.0
    assert out["region"].iloc[0] == "Sin región"
    assert pd.isna(out["calificacion_cliente"].iloc[0])  # no se imputa
    assert metricas["descuento_imputado_a_cero"] == 1
    assert metricas["region_imputada_sin_region"] == 1


# ---------------------------------------------------------------------------
# Pipeline completo
# ---------------------------------------------------------------------------
def _df_sintetico() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "id_venta": ["V-1", "V-2", "V-3", "V-4", "V-5"],
            "fecha": ["2025-01-15", "2025-01-15", "2025-02-20", "no-fecha", "2025-03-10"],
            "categoria": [" ELECTRONICA ", "Electrónica", "ropa", "Ropa", "Ropa"],
            "producto": ["Tablet", "Tablet", "Camiseta", "Camiseta", "Camiseta"],
            "producto_id": ["P01", "P01", "P02", "P02", "P02"],
            "region": ["Antioquia", "Antioquia", "Valle del Cauca", "Valle del Cauca", np.nan],
            "ciudad": ["Medellín", "Medellín", "Cali", "Cali", "Cali"],
            "canal": ["Online", "Online", "Tienda física", "Online", "Online"],
            "metodo_pago": ["Efectivo", "Efectivo", "PSE/Nequi", "Efectivo", "Efectivo"],
            "cantidad": [1, 1, -2, 2, 3],           # fila 3: negativa (inválida)
            "precio_unitario": [100.0, 100.0, 50.0, 0.0, 50.0],  # fila 4: precio 0
            "descuento": [0.1, 0.1, 0.0, np.nan, 0.0],
            "calificacion_cliente": [5.0, 5.0, 4.0, 3.0, np.nan],
            "venta_total": [90.0, 9999.0, -100.0, 0.0, 150.0],  # fila 2: total corrupto
        }
    )


def test_pipeline_integridad():
    df_limpio, resumen = pipeline(_df_sintetico())

    # Sin duplicados, sin fechas inválidas, sin registros inválidos
    assert not df_limpio.duplicated().any()
    assert df_limpio["fecha"].notna().all()
    assert (df_limpio["cantidad"] > 0).all()
    assert (df_limpio["precio_unitario"] > 0).all()

    # venta_total siempre consistente con la fórmula oficial
    esperado = calcular_venta_total(
        df_limpio["cantidad"], df_limpio["precio_unitario"], df_limpio["descuento"]
    )
    assert np.allclose(df_limpio["venta_total"], np.asarray(esperado))

    # Categorías y regiones canónicas
    assert set(df_limpio["categoria"].unique()) <= {
        "Alimentos", "Belleza", "Deportes", "Electrónica", "Hogar", "Ropa",
    }
    assert "Sin región" in set(df_limpio["region"].unique())

    # Columnas temporales presentes
    for col in ["anio", "mes", "nombre_mes", "trimestre", "dia_semana", "nombre_dia", "anio_mes"]:
        assert col in df_limpio.columns

    # El resumen documenta el proceso
    assert resumen["filas_iniciales"] == 5
    assert resumen["totales_corregidos"] >= 1
