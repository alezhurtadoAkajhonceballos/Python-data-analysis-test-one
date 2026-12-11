# Informe de calidad de datos

Generado automáticamente por `src/limpiar_datos.py` sobre `data/raw/ventas_raw.csv`.

## Resumen de filas

| Métrica | Valor |
|---|---|
| Filas iniciales | 27,846 |
| Filas finales | 27,165 |
| Filas eliminadas | 681 |

## Acciones de limpieza

| Acción | Registros afectados |
|---|---|
| Duplicados eliminados | 546 |
| Categorías unificadas (variantes → canónicas) | 31 → 6 |
| Fechas inválidas eliminadas | 0 |
| Cantidades no positivas eliminadas | 81 |
| Precios no positivos eliminados | 54 |
| Descuentos faltantes imputados a 0 | 543 |
| Regiones faltantes imputadas a 'Sin región' | 273 |
| Calificaciones faltantes conservadas (NaN) | 815 |
| venta_total recalculados con discrepancia | 1,378 |

## Criterios aplicados

- `venta_total = cantidad × precio_unitario × (1 − descuento)`.
- Las cantidades negativas se tratan como devoluciones mal registradas y se excluyen del análisis de ventas.
- Las calificaciones faltantes se conservan como `NaN` para no sesgar la satisfacción promedio.
- Se agregaron columnas temporales (`anio`, `mes`, `nombre_mes`, `trimestre`, `dia_semana`, `nombre_dia`, `anio_mes`) para el análisis exploratorio.
