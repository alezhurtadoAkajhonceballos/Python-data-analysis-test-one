"""
Generación del dataset sintético de ventas retail (datos crudos).

Empresa "Andes Retail S.A.S." — cadena de tiendas colombiana.
Periodo: 2025-01-01 a 2026-11-30 (23 meses).

El dataset se genera con semilla fija (SEED = 42) para que sea 100%
reproducible. A propósito se inyectan problemas de calidad de datos
(valores faltantes, duplicados, categorías inconsistentes, cantidades
negativas, precios en cero y totales corruptos) para que el proceso de
limpieza forme parte de la evidencia del análisis.

Uso:
    python src/generate_data.py
Salida:
    data/raw/ventas_raw.csv
"""
from __future__ import annotations

import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "raw" / "ventas_raw.csv"

# (categoria, producto, precio_base COP)
PRODUCTOS = [
    ("Electrónica", "Audífonos Bluetooth", 180_000),
    ("Electrónica", "Smartwatch Deportivo", 350_000),
    ("Electrónica", "Cargador Rápido USB-C", 60_000),
    ("Electrónica", "Parlante Portátil", 120_000),
    ("Electrónica", 'Tablet 10"', 900_000),
    ("Electrónica", "Webcam HD", 150_000),
    ("Ropa", "Camiseta de Algodón", 45_000),
    ("Ropa", "Jeans Clásicos", 130_000),
    ("Ropa", "Chaqueta Impermeable", 220_000),
    ("Ropa", "Zapatillas Urbanas", 190_000),
    ("Ropa", "Gorra Deportiva", 35_000),
    ("Ropa", "Vestido Casual", 150_000),
    ("Hogar", "Juego de Ollas", 280_000),
    ("Hogar", "Licuadora Profesional", 180_000),
    ("Hogar", "Lámpara LED de Mesa", 70_000),
    ("Hogar", "Set de Toallas Premium", 60_000),
    ("Hogar", "Cafetera Goteo", 220_000),
    ("Hogar", "Organizador Modular", 55_000),
    ("Deportes", "Balón Profesional", 90_000),
    ("Deportes", "Mancuernas 10 kg", 160_000),
    ("Deportes", "Bicicleta Urbana", 1_200_000),
    ("Deportes", "Esterilla de Yoga", 60_000),
    ("Deportes", "Botella Térmica", 45_000),
    ("Deportes", "Raqueta de Tenis", 310_000),
    ("Alimentos", "Café Premium 500 g", 38_000),
    ("Alimentos", "Aceite de Oliva", 42_000),
    ("Alimentos", "Chocolate Artesanal", 22_000),
    ("Alimentos", "Combo Snacks", 28_000),
    ("Alimentos", "Té Orgánico", 18_000),
    ("Alimentos", "Miel Pura de Abeja", 30_000),
    ("Belleza", "Crema Hidratante", 55_000),
    ("Belleza", "Perfume Árabe", 210_000),
    ("Belleza", "Kit Skincare", 130_000),
    ("Belleza", "Protector Solar SPF50", 48_000),
    ("Belleza", "Shampoo Profesional", 35_000),
    ("Belleza", "Base de Maquillaje", 62_000),
]

PRODUCTO_IDS = {nombre: f"P{i + 1:03d}" for i, (_, nombre, _) in enumerate(PRODUCTOS)}

REGIONES = {
    "Antioquia": ["Medellín", "Bello", "Envigado"],
    "Bogotá D.C.": ["Bogotá"],
    "Valle del Cauca": ["Cali", "Palmira"],
    "Costa Caribe": ["Barranquilla", "Cartagena", "Santa Marta"],
    "Eje Cafetero": ["Pereira", "Armenia", "Manizales"],
    "Santanderes": ["Bucaramanga", "Cúcuta"],
}
PESO_REGIONES = {
    "Antioquia": 0.24,
    "Bogotá D.C.": 0.28,
    "Valle del Cauca": 0.16,
    "Costa Caribe": 0.13,
    "Eje Cafetero": 0.10,
    "Santanderes": 0.09,
}

CANALES = ["Tienda física", "Online", "Catálogo"]
PESO_CANALES = [0.55, 0.35, 0.10]

PAGOS = ["Tarjeta crédito", "Tarjeta débito", "PSE/Nequi", "Efectivo"]
PESO_PAGOS = [0.32, 0.25, 0.22, 0.21]

DESCUENTOS = [0.0, 0.05, 0.10, 0.15, 0.20, 0.30]
PESO_DESCUENTOS = [0.40, 0.22, 0.18, 0.10, 0.07, 0.03]

CALIFICACIONES = [1, 2, 3, 4, 5]
PESO_CALIFICACIONES = [0.03, 0.05, 0.12, 0.32, 0.48]

# Estacionalidad por mes (1-12): pico en diciembre, repunte mitad de año
FACTOR_MES = {
    1: 0.80, 2: 0.85, 3: 0.95, 4: 0.95, 5: 1.05, 6: 1.15,
    7: 1.20, 8: 0.95, 9: 0.90, 10: 1.00, 11: 1.15, 12: 1.80,
}
FACTOR_DIA_SEMANA = {0: 0.90, 1: 0.90, 2: 0.95, 3: 1.00, 4: 1.15, 5: 1.30, 6: 1.10}


def _quitar_acentos(texto: str) -> str:
    return "".join(
        c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn"
    )


def _categoria_sucia(categoria: str, rng: np.random.Generator) -> str:
    """Devuelve una variante inconsistente de una categoría."""
    variantes = [
        categoria.upper(),
        categoria.lower(),
        f" {categoria} ",
        _quitar_acentos(categoria).upper(),
        _quitar_acentos(categoria).lower() + " ",
    ]
    return str(rng.choice(variantes))


def generar_transacciones(rng: np.random.Generator) -> pd.DataFrame:
    fechas = pd.date_range("2025-01-01", "2026-11-30", freq="D")
    registros = []

    for fecha in fechas:
        factor = (
            FACTOR_MES[fecha.month]
            * FACTOR_DIA_SEMANA[fecha.weekday()]
            * (1.18 if fecha.year == 2026 else 1.0)  # crecimiento interanual
        )
        n_ventas = rng.poisson(34 * factor)

        for _ in range(n_ventas):
            idx_prod = rng.integers(0, len(PRODUCTOS))
            categoria, producto, precio_base = PRODUCTOS[idx_prod]

            region = str(rng.choice(list(REGIONES), p=list(PESO_REGIONES.values())))
            ciudad = str(rng.choice(REGIONES[region]))
            canal = str(rng.choice(CANALES, p=PESO_CANALES))
            metodo_pago = str(rng.choice(PAGOS, p=PESO_PAGOS))
            descuento = float(rng.choice(DESCUENTOS, p=PESO_DESCUENTOS))

            # Cantidad: la mayoría compra 1-5 unidades; pocas compras al por mayor
            if rng.random() < 0.04:
                cantidad = int(rng.integers(6, 21))
            else:
                cantidad = int(rng.integers(1, 6))

            precio_unitario = round(precio_base * (1 + rng.normal(0, 0.03)), -3)
            calificacion = int(rng.choice(CALIFICACIONES, p=PESO_CALIFICACIONES))
            venta_total = round(cantidad * precio_unitario * (1 - descuento), 2)

            registros.append(
                {
                    "fecha": fecha.strftime("%Y-%m-%d"),
                    "categoria": categoria,
                    "producto": producto,
                    "producto_id": PRODUCTO_IDS[producto],
                    "region": region,
                    "ciudad": ciudad,
                    "canal": canal,
                    "metodo_pago": metodo_pago,
                    "cantidad": cantidad,
                    "precio_unitario": precio_unitario,
                    "descuento": descuento,
                    "calificacion_cliente": calificacion,
                    "venta_total": venta_total,
                }
            )

    df = pd.DataFrame(registros)
    return df


def inyectar_problemas_calidad(df: pd.DataFrame, rng: np.random.Generator) -> pd.DataFrame:
    """Inyecta problemas típicos de calidad de datos sobre una copia."""
    df = df.copy()
    n = len(df)

    # 1) Categorías con formato inconsistente (~0.5 %)
    idx = rng.choice(n, size=int(n * 0.005), replace=False)
    df.loc[idx, "categoria"] = [
        _categoria_sucia(c, rng) for c in df.loc[idx, "categoria"]
    ]

    # 2) Calificación faltante (~3 %)
    idx = rng.choice(n, size=int(n * 0.03), replace=False)
    df.loc[idx, "calificacion_cliente"] = np.nan

    # 3) Descuento faltante (~2 %)
    idx = rng.choice(n, size=int(n * 0.02), replace=False)
    df.loc[idx, "descuento"] = np.nan

    # 4) Región faltante (~1 %)
    idx = rng.choice(n, size=int(n * 0.01), replace=False)
    df.loc[idx, "region"] = np.nan

    # 5) Cantidades negativas / devoluciones mal registradas (~0.3 %)
    idx = rng.choice(n, size=int(n * 0.003), replace=False)
    df.loc[idx, "cantidad"] = -df.loc[idx, "cantidad"]

    # 6) Precios en cero (~0.2 %)
    idx = rng.choice(n, size=int(n * 0.002), replace=False)
    df.loc[idx, "precio_unitario"] = 0.0

    # 7) venta_total corrupto en ~5 % de filas (sin descuento o con otra cantidad)
    idx = rng.choice(n, size=int(n * 0.05), replace=False)
    mitad = len(idx) // 2
    df.loc[idx[:mitad], "venta_total"] = (
        df.loc[idx[:mitad], "cantidad"] * df.loc[idx[:mitad], "precio_unitario"]
    )  # sin aplicar descuento
    df.loc[idx[mitad:], "venta_total"] = (
        df.loc[idx[mitad:], "cantidad"] * df.loc[idx[mitad:], "precio_unitario"] * 2
    )

    # 8) Duplicados exactos (~2 %) — se generan al final para que copien
    #    fielmente los problemas ya inyectados
    duplicados = df.sample(frac=0.02, random_state=SEED)
    df = pd.concat([df, duplicados], ignore_index=True)

    # Mezclar filas y asignar identificadores
    df = df.sample(frac=1.0, random_state=SEED).reset_index(drop=True)
    df.insert(0, "id_venta", [f"V-{i + 1:06d}" for i in range(len(df))])
    return df


def main() -> None:
    rng = np.random.default_rng(SEED)
    OUT.parent.mkdir(parents=True, exist_ok=True)

    df = generar_transacciones(rng)
    df = inyectar_problemas_calidad(df, rng)
    df.to_csv(OUT, index=False)

    print(f"Dataset generado: {OUT}")
    print(f"Filas: {len(df):,} | Columnas: {df.shape[1]}")
    print(f"Periodo: {df['fecha'].min()} → {df['fecha'].max()}")
    print(f"Tamaño: {OUT.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
