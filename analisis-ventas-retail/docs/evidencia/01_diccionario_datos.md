# Diccionario de datos

**Proyecto:** Análisis de ventas retail — *Andes Retail S.A.S.*
**Fuente:** `data/raw/ventas_raw.csv` (datos crudos) y
`data/processed/ventas_limpio.csv` (datos procesados).

Los datos son **sintéticos** y se generan con `src/generate_data.py`
(semilla `SEED = 42`), por lo que son 100 % reproducibles.

## Dataset crudo — `ventas_raw.csv`

| # | Columna | Tipo | Descripción | Ejemplo |
|---|---|---|---|---|
| 1 | `id_venta` | texto | Identificador único de la transacción | `V-000001` |
| 2 | `fecha` | fecha (texto ISO) | Fecha de la venta | `2025-01-15` |
| 3 | `categoria` | texto | Categoría del producto (6 canónicas; el crudo incluye variantes sucias) | `Electrónica` |
| 4 | `producto` | texto | Nombre comercial del producto (36 productos) | `Smartwatch Deportivo` |
| 5 | `producto_id` | texto | Identificador del producto | `P002` |
| 6 | `region` | texto | Región de Colombia de la tienda (puede faltar en el crudo) | `Antioquia` |
| 7 | `ciudad` | texto | Ciudad de la venta | `Medellín` |
| 8 | `canal` | texto | Canal de venta: `Tienda física`, `Online`, `Catálogo` | `Online` |
| 9 | `metodo_pago` | texto | Método de pago | `Tarjeta crédito` |
| 10 | `cantidad` | entero | Unidades vendidas (en el crudo puede ser negativa: devolución mal registrada) | `3` |
| 11 | `precio_unitario` | decimal | Precio unitario en COP (en el crudo puede ser 0 por error) | `350000.0` |
| 12 | `descuento` | decimal | Fracción de descuento aplicada, entre 0 y 0.5 (puede faltar) | `0.1` |
| 13 | `calificacion_cliente` | entero 1–5 | Satisfacción del cliente (puede faltar) | `5` |
| 14 | `venta_total` | decimal | Total de la venta en COP. En el crudo ~5 % no cumple la fórmula oficial | `945000.0` |

**Regla de negocio:** `venta_total = cantidad × precio_unitario × (1 − descuento)`.

## Dataset procesado — `ventas_limpio.csv`

Incluye las 14 columnas anteriores ya saneadas y 7 columnas temporales
derivadas:

| Columna | Tipo | Descripción | Ejemplo |
|---|---|---|---|
| `anio` | entero | Año de la venta | `2025` |
| `mes` | entero | Mes (1–12) | `12` |
| `nombre_mes` | texto | Nombre del mes en español | `Diciembre` |
| `trimestre` | entero | Trimestre (1–4) | `4` |
| `dia_semana` | entero | Día de la semana (0 = lunes … 6 = domingo) | `4` |
| `nombre_dia` | texto | Nombre del día en español | `Viernes` |
| `anio_mes` | texto | Periodo mensual (para series de tiempo) | `2025-12` |

### Transformaciones aplicadas (resumen)

| Transformación | Detalle |
|---|---|
| Deduplicación | Se eliminan filas exactamente repetidas (546 en el dataset base) |
| Estandarización | Categorías, canales, pagos y regiones → formas canónicas (31 → 6 categorías) |
| Fechas | Conversión a `datetime`; se descartan inválidas |
| Inválidos | Se excluyen `cantidad ≤ 0` (81) y `precio_unitario ≤ 0` (54) |
| Faltantes | `descuento` → 0; `region` → `'Sin región'`; `calificacion_cliente` se conserva `NaN` |
| Recálculo | `venta_total` siempre se recalcula con la fórmula oficial (1.378 corregidos) |
| Derivadas | +7 columnas temporales para análisis de estacionalidad |

## Valores de referencia

- **Categorías (canónicas):** Alimentos, Belleza, Deportes, Electrónica, Hogar, Ropa
- **Regiones:** Antioquia, Bogotá D.C., Costa Caribe, Eje Cafetero, Santanderes, Valle del Cauca (+ `Sin región`)
- **Canales:** Tienda física, Online, Catálogo
- **Métodos de pago:** Efectivo, PSE/Nequi, Tarjeta crédito, Tarjeta débito
- **Moneda:** pesos colombianos (COP)
